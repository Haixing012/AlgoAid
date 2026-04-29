import json
import uuid
from typing import AsyncGenerator, Optional, Dict, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.topic import Topic
from app.models.quiz import QuizQuestion, UserAnswer
from app.models.question_bank import QuestionBank
from app.models.user_question_record import UserQuestionRecord
from app.models.error_notebook import ErrorNotebook
from app.services.llm_service import llm_generate, llm
from app.prompts.quiz_prompts import QUIZ_GENERATION_PROMPT, ERROR_REASON_PROMPT
from loguru import logger


async def generate_questions(
    topic_slug: str,
    difficulty: str = "beginner",
    db: Optional[AsyncSession] = None,
    user_id: Optional[int] = None,
) -> AsyncGenerator[str, None]:
    """生成 5 道选择题，优先从题库获取，不足则 AI 生成，流式返回进度"""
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
    saved_questions = []
    bank_used = 0

    # 1. 优先从题库获取用户未做过的题目
    if user_id and db and topic:
        bank_query = select(QuestionBank).where(QuestionBank.topic_id == topic.id, QuestionBank.difficulty == difficulty)
        subq = select(UserQuestionRecord.question_id).where(
            UserQuestionRecord.user_id == user_id
        )
        bank_query = bank_query.where(QuestionBank.id.not_in(subq))
        bank_query = bank_query.order_by(func.rand()).limit(5)
        bank_result = await db.execute(bank_query)
        bank_questions = bank_result.scalars().all()

        if bank_questions:
            logger.info("题库命中 | topic: {} | difficulty: {} | 命中: {} 题", topic_name, difficulty, len(bank_questions))
            for bq in bank_questions:
                question = QuizQuestion(
                    topic_id=topic.id,
                    session_id=session_id,
                    question_text=bq.question_text,
                    options=bq.options,
                    correct_answer=bq.correct_answer,
                    explanation=bq.explanation,
                    difficulty=difficulty,
                    bank_question_id=bq.id,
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
            bank_used = len(bank_questions)
            yield f"data: {json.dumps({'step': f'从题库获取 {bank_used} 道题目'})}\n\n"
        else:
            logger.info("题库未命中 | topic: {} | difficulty: {} | 无未做题目", topic_name, difficulty)

        if bank_used < 5 and bank_used > 0:
            yield f"data: {json.dumps({'step': '题库题目不足，AI 生成剩余题目...'})}\n\n"

    # 2. 题库不足 5 道，AI 生成剩余
    ai_needed = 5 - bank_used
    if ai_needed > 0:
        logger.info("AI 生成题目开始 | topic: {} | difficulty: {} | 需要: {} 题", topic_name, difficulty, ai_needed)
        yield f"data: {json.dumps({'step': '正在搜索相关资料...'})}\n\n"
        from app.services.tavily_service import search_topic_context
        search_context_raw = await search_topic_context(topic_name, topic_description)
        search_context = f"\n参考资料：\n{search_context_raw}\n\n请基于以上参考资料和自身知识生成题目。" if search_context_raw else ""

        prompt = QUIZ_GENERATION_PROMPT.format_messages(
            topic_name=topic_name,
            topic_description=topic_description,
            difficulty=difficulty,
            search_context=search_context,
        )

        try:
            response = await llm.ainvoke(prompt)
            content = response.content.strip()
            if content.startswith("```"):
                lines = content.split("\n")
                content = "\n".join(lines[1:-1]) if lines[-1].strip() == "```" else "\n".join(lines[1:])
                content = content.strip()

            questions_data = json.loads(content)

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

                # 3.2 自动存入题库（去重）
                await _save_ai_to_bank(questions_data, topic.id, difficulty, db)

            await db.commit()
            logger.info("AI 生成题目完成 | topic: {} | 生成: {} 题 | 已入库", topic_name, len(questions_data))

        except Exception as e:
            if saved_questions:
                await db.commit()
            else:
                logger.error("AI 生成题目失败 | topic: {} | 错误: {}", topic_name, str(e))
                yield f"data: {json.dumps({'step': 'error', 'error': str(e)})}\n\n"
                return

    # 3.3 若仍然不足（AI 返回数量不够），从已做题目中补充（正确率最低优先）
    if len(saved_questions) < 5 and user_id and db and topic:
        supplement_needed = 5 - len(saved_questions)
        logger.info("题目不足，从已做题目补充 | topic: {} | 需要: {} 题", topic_name, supplement_needed)
        done_ids = [q["id"] for q in saved_questions]
        done_qids = set()
        if bank_used > 0:
            bank_ids = [bq.id for bq in bank_questions]
            done_qids.update(bank_ids)

        supplement_query = (
            select(QuestionBank, UserQuestionRecord)
            .join(UserQuestionRecord, UserQuestionRecord.question_id == QuestionBank.id)
            .where(
                UserQuestionRecord.user_id == user_id,
                QuestionBank.topic_id == topic.id,
                QuestionBank.difficulty == difficulty,
                QuestionBank.id.not_in(done_qids) if done_qids else True,
            )
            .order_by(
                (UserQuestionRecord.correct_count / func.nullif(UserQuestionRecord.attempt_count, 0)).asc()
            )
            .limit(supplement_needed)
        )
        supp_result = await db.execute(supplement_query)
        rows = supp_result.all()

        if rows:
            logger.info("已做题目补充 | topic: {} | 补充: {} 题", topic_name, len(rows))
        else:
            logger.info("已做题目补充 | topic: {} | 无可用题目", topic_name)

        for bq, _ in rows:
            question = QuizQuestion(
                topic_id=topic.id,
                session_id=session_id,
                question_text=bq.question_text,
                options=bq.options,
                correct_answer=bq.correct_answer,
                explanation=bq.explanation,
                difficulty=difficulty,
                bank_question_id=bq.id,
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

        if rows:
            await db.commit()

    yield f"data: {json.dumps({'step': 'completed', 'session_id': session_id, 'questions': saved_questions})}\n\n"


async def _save_ai_to_bank(questions_data: List[dict], topic_id: int, difficulty: str, db: AsyncSession):
    """将 AI 生成的题目存入题库（去重）"""
    from app.models.question_bank import QuestionBank
    for q in questions_data:
        text_hash = QuestionBank.compute_hash(topic_id, q["question"])
        existing = await db.execute(
            select(QuestionBank).where(
                QuestionBank.topic_id == topic_id,
                QuestionBank.text_hash == text_hash,
            )
        )
        if existing.scalar_one_or_none():
            continue
        bank_q = QuestionBank(
            topic_id=topic_id,
            question_text=q["question"],
            options=q["options"],
            correct_answer=q["answer"],
            explanation=q["explanation"],
            difficulty=difficulty,
            text_hash=text_hash,
        )
        db.add(bank_q)


async def submit_answers(
    session_id: str,
    answers: Dict[int, str],
    db: AsyncSession,
    user_id: Optional[int] = None,
) -> dict:
    """提交答案并评分"""
    logger.info("答题提交 | session: {} | 题数: {} | user_id: {}", session_id, len(answers), user_id)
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

        # 更新 UserQuestionRecord（如果是题库题目）
        if question.bank_question_id and user_id:
            await _update_user_question_record(
                user_id=user_id,
                bank_question_id=question.bank_question_id,
                is_correct=is_correct,
                db=db,
            )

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

            await _save_to_error_notebook(question, selected, error_reason, db, user_id=user_id)

        results.append(result_item)

    await db.commit()

    logger.info("答题完成 | session: {} | 总题数: {} | 正确: {} | 正确率: {:.1f}%",
                 session_id, len(answers), correct_count, correct_count / len(answers) * 100 if answers else 0)

    return {
        "session_id": session_id,
        "total": len(answers),
        "correct_count": correct_count,
        "results": results,
    }


async def _update_user_question_record(
    user_id: int,
    bank_question_id: int,
    is_correct: bool,
    db: AsyncSession,
):
    """更新用户题目记录"""
    result = await db.execute(
        select(UserQuestionRecord).where(
            UserQuestionRecord.user_id == user_id,
            UserQuestionRecord.question_id == bank_question_id,
        )
    )
    record = result.scalar_one_or_none()

    if record:
        record.attempt_count += 1
        if is_correct:
            record.correct_count += 1
        record.last_answer_correct = is_correct
        from datetime import datetime
        record.last_attempt_at = datetime.now()
    else:
        from datetime import datetime
        record = UserQuestionRecord(
            user_id=user_id,
            question_id=bank_question_id,
            attempt_count=1,
            correct_count=1 if is_correct else 0,
            last_answer_correct=is_correct,
            first_attempt_at=datetime.now(),
            last_attempt_at=datetime.now(),
        )
        db.add(record)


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
