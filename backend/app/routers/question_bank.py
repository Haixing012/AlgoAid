from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.database import get_db
from app.models.question_bank import QuestionBank
from app.models.user_question_record import UserQuestionRecord
from app.models.topic import Topic
from app.models.user import User
from app.auth.deps import get_optional_user

router = APIRouter(prefix="/api/question-bank", tags=["题库"])


@router.get("")
async def list_bank_questions(
    topic_id: Optional[int] = None,
    difficulty: Optional[str] = None,
    limit: int = 5,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    """获取题库题目，排除用户已做过的"""
    query = select(QuestionBank)

    if topic_id:
        query = query.where(QuestionBank.topic_id == topic_id)
    if difficulty:
        query = query.where(QuestionBank.difficulty == difficulty)

    # 排除用户已做过的题目
    if user:
        subq = select(UserQuestionRecord.question_id).where(
            UserQuestionRecord.user_id == user.id
        )
        query = query.where(QuestionBank.id.not_in(subq))

    query = query.order_by(func.rand()).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.post("/save")
async def save_to_bank(
    topic_slug: str,
    difficulty: str = "beginner",
    db: AsyncSession = Depends(get_db),
):
    """将当前主题的 AI 生成题目批量存入题库（去重）"""
    result = await db.execute(select(Topic).where(Topic.slug == topic_slug, Topic.is_active == True))
    topic = result.scalar_one_or_none()
    if not topic:
        raise HTTPException(status_code=404, detail="主题不存在")

    # 查询该 topic 下所有 session 的题目
    from app.models.quiz import QuizQuestion
    qs_result = await db.execute(
        select(QuizQuestion).where(
            QuizQuestion.topic_id == topic.id,
            QuizQuestion.difficulty == difficulty,
        )
    )
    questions = qs_result.scalars().all()

    saved = 0
    for q in questions:
        text_hash = QuestionBank.compute_hash(topic.id, q.question_text)
        existing = await db.execute(
            select(QuestionBank).where(
                QuestionBank.topic_id == topic.id,
                QuestionBank.text_hash == text_hash,
            )
        )
        if existing.scalar_one_or_none():
            continue
        bank_q = QuestionBank(
            topic_id=topic.id,
            question_text=q.question_text,
            options=q.options,
            correct_answer=q.correct_answer,
            explanation=q.explanation,
            difficulty=q.difficulty,
            text_hash=text_hash,
        )
        db.add(bank_q)
        saved += 1

    await db.commit()
    return {"saved": saved, "total": len(questions)}
