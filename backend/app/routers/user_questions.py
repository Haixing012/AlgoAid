from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, func
from app.database import get_db
from app.models.quiz import QuizQuestion, UserAnswer
from app.models.user import User
from app.auth.deps import get_current_user

router = APIRouter(prefix="/api/user/questions", tags=["用户题目"])


@router.get("/done")
async def done_questions(
    topic_id: Optional[int] = None,
    is_correct: Optional[bool] = None,
    page: int = 1,
    per_page: int = 20,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """分页返回用户做过的题目"""
    # 先查 user_answers 获取该用户的答题记录
    query = (
        select(UserAnswer)
        .where(UserAnswer.user_id == user.id)
    )

    # 通过 question_id 关联到 quiz_questions 获取 topic_id 过滤
    if topic_id is not None:
        subq = select(QuizQuestion.id).where(QuizQuestion.topic_id == topic_id)
        query = query.where(UserAnswer.question_id.in_(subq))

    if is_correct is not None:
        query = query.where(UserAnswer.is_correct == is_correct)

    # 总数
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar()

    # 分页
    query = query.order_by(desc(UserAnswer.created_at))
    query = query.offset((page - 1) * per_page).limit(per_page)
    result = await db.execute(query)
    answers = result.scalars().all()

    # 批量获取 question 详情
    qids = list(set(a.question_id for a in answers))
    questions_map = {}
    if qids:
        qs = await db.execute(select(QuizQuestion).where(QuizQuestion.id.in_(qids)))
        for q in qs.scalars().all():
            questions_map[q.id] = q

    items = []
    for a in answers:
        q = questions_map.get(a.question_id)
        if not q:
            continue
        items.append({
            "answer_id": a.id,
            "question_id": a.question_id,
            "question_text": q.question_text,
            "options": q.options,
            "correct_answer": q.correct_answer,
            "explanation": q.explanation,
            "difficulty": q.difficulty,
            "selected_answer": a.selected_answer,
            "is_correct": a.is_correct,
            "answered_at": a.created_at.isoformat() if a.created_at else None,
        })

    return {
        "items": items,
        "total": total,
        "page": page,
        "per_page": per_page,
    }
