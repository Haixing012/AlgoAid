import json
import uuid
from typing import AsyncGenerator, Optional, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.topic import Topic
from app.models.quiz import QuizQuestion, UserAnswer
from app.models.error_notebook import ErrorNotebook
from app.services.llm_service import llm_generate, llm
from app.prompts.quiz_prompts import QUIZ_GENERATION_PROMPT, ERROR_REASON_PROMPT


async def generate_questions(
    topic_slug: str,
    difficulty: str = "beginner",
    db: Optional[AsyncSession] = None,
) -> AsyncGenerator[str, None]:
    """生成 5 道选择题，流式返回进度"""
    # 获取主题
    if db:
        result = await db.execute(select(Topic).where(Topic.slug == topic_slug, Topic.is_active == True))
        topic = result.scalar_one_or_none()
        if not topic:
            yield f"data: {json.dumps({'step': 'error', 'error': '主题不存在'})}\n\n"
            return
        topic_name = topic.name
        topic_description = topic.description
    else:
        topic_name = topic_slug
        topic_description = ""

    session_id = uuid.uuid4().hex[:16]

    # 构建提示
    prompt = QUIZ_GENERATION_PROMPT.format_messages(
        topic_name=topic_name,
        topic_description=topic_description,
        difficulty=difficulty,
    )

    try:
        response = await llm.ainvoke(prompt)
        content = response.content.strip()
        if content.startswith("```"):
            lines = content.split("\n")
            content = "\n".join(lines[1:-1]) if lines[-1].strip() == "```" else "\n".join(lines[1:])
            content = content.strip()

        questions_data = json.loads(content)

        # 保存到数据库
        saved_questions = []
        if db and topic:
            for q in questions_data:
                question = QuizQuestion(
                    topic_id=topic.id,
                    session_id=session_id,
                    question_text=q["question"],
                    options=q["options"],
                    correct_answer=q["answer"],
                    explanation=q["explanation"],
                    difficulty=difficulty,
                )
                db.add(question)
                await db.flush()
                saved_questions.append({
                    "id": question.id,
                    "topic_id": question.topic_id,
                    "question_text": question.question_text,
                    "options": question.options,
                    "difficulty": question.difficulty,
                })
            await db.commit()

        yield f"data: {json.dumps({'step': 'completed', 'session_id': session_id, 'questions': saved_questions or questions_data})}\n\n"

    except Exception as e:
        yield f"data: {json.dumps({'step': 'error', 'error': str(e)})}\n\n"


async def submit_answers(
    session_id: str,
    answers: Dict[int, str],
    db: AsyncSession,
    user_id: Optional[int] = None,
) -> dict:
    """提交答案并评分"""
    question_ids = list(answers.keys())
    result = await db.execute(select(QuizQuestion).where(QuizQuestion.id.in_(question_ids)))
    questions = {q.id: q for q in result.scalars().all()}

    correct_count = 0
    results = []

    for qid, selected in answers.items():
        question = questions.get(qid)
        if not question:
            continue

        is_correct = selected == question.correct_answer
        if is_correct:
            correct_count += 1

        # 记录用户答案
        user_answer = UserAnswer(
            question_id=qid,
            selected_answer=selected,
            is_correct=is_correct,
            session_id=session_id,
            user_id=user_id,
        )
        db.add(user_answer)

        result_item = {
            "question_id": question.id,
            "question_text": question.question_text,
            "options": question.options,
            "selected_answer": selected,
            "correct_answer": question.correct_answer,
            "is_correct": is_correct,
            "explanation": question.explanation,
            "error_reason": None,
        }

        # 如果答错，生成错误原因并保存到错题本
        if not is_correct:
            error_reason = await _generate_error_reason(question, selected)
            result_item["error_reason"] = error_reason

            # 保存到错题本
            await _save_to_error_notebook(question, selected, error_reason, db, user_id=user_id)

        results.append(result_item)

    await db.commit()

    return {
        "session_id": session_id,
        "total": len(answers),
        "correct_count": correct_count,
        "results": results,
    }


async def _generate_error_reason(question: QuizQuestion, user_answer: str) -> str:
    """调用 LLM 生成错误原因"""
    prompt = ERROR_REASON_PROMPT.format_messages(
        question_text=question.question_text,
        options=json.dumps(question.options, ensure_ascii=False),
        correct_answer=question.correct_answer,
        correct_explanation=question.explanation,
        user_answer=user_answer,
    )
    try:
        response = await llm.ainvoke(prompt)
        return response.content.strip()
    except Exception:
        return f"正确答案是 {question.correct_answer}：{question.explanation}"


async def _save_to_error_notebook(
    question: QuizQuestion,
    user_answer: str,
    error_reason: str,
    db: AsyncSession,
    user_id: Optional[int] = None,
):
    """保存错题到错题本（若已存在则累加错误次数）"""
    filters = [ErrorNotebook.topic_id == question.topic_id, ErrorNotebook.question_text == question.question_text]
    if user_id:
        filters.append(ErrorNotebook.user_id == user_id)
    result = await db.execute(select(ErrorNotebook).where(*filters))
    existing = result.scalar_one_or_none()

    if existing:
        existing.error_count += 1
        existing.user_answer = user_answer
        existing.error_reason = error_reason
        from datetime import datetime
        existing.last_error_at = datetime.now()
    else:
        from datetime import datetime
        entry = ErrorNotebook(
            topic_id=question.topic_id,
            question_text=question.question_text,
            options=question.options,
            correct_answer=question.correct_answer,
            user_answer=user_answer,
            error_reason=error_reason,
            error_count=1,
            last_error_at=datetime.now(),
            user_id=user_id,
        )
        db.add(entry)
