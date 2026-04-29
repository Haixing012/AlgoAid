from typing import Dict, Optional
from fastapi import APIRouter, Depends, Body, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, exists
from app.database import get_db
from app.models.quiz import QuizQuestion, UserAnswer
from app.schemas.quiz import QuizSubmitRequest
from app.services.quiz_service import generate_questions, submit_answers
from app.services.assessment_service import evaluate_knowledge
from app.auth.deps import get_optional_user
from app.models.user import User

router = APIRouter(prefix="/api/quiz", tags=["答题引擎"])


@router.post("/generate/{topic_slug}")
async def generate_quiz(
    topic_slug: str,
    difficulty: str = "beginner",
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    """生成 5 道题目，优先从题库获取，SSE 流式返回"""
    return StreamingResponse(
        generate_questions(topic_slug, difficulty, db, user_id=user.id if user else None),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@router.post("/submit")
async def submit_quiz(
    body: QuizSubmitRequest,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    """提交答案并评分"""
    result = await submit_answers(body.session_id, body.answers, db, user_id=user.id if user else None)
    return result


@router.post("/submit-and-evaluate")
async def submit_and_evaluate(
    session_id: str = Body(...),
    topic_id: int = Body(...),
    answers: Dict[int, str] = Body(...),
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    """提交答案、评分并生成 AI 评估"""
    result = await submit_answers(session_id, answers, db, user_id=user.id if user else None)

    # 生成 AI 评估
    assessment = await evaluate_knowledge(
        topic_id=topic_id,
        session_id=session_id,
        correct_count=result["correct_count"],
        total=result["total"],
        results=result["results"],
        db=db,
    )

    return {**result, "assessment": assessment}


@router.get("/session/{session_id}")
async def get_session(
    session_id: str,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    """获取答题会话信息，用于页面刷新后恢复"""
    result = await db.execute(
        select(QuizQuestion).where(QuizQuestion.session_id == session_id).order_by(QuizQuestion.id)
    )
    questions = result.scalars().all()
    if not questions:
        raise HTTPException(status_code=404, detail="答题会话不存在或已过期")

    # 检查是否已提交
    submitted = await db.execute(
        select(exists().where(UserAnswer.session_id == session_id))
    )
    already_submitted = submitted.scalar() or False

    return {
        "session_id": session_id,
        "submitted": already_submitted,
        "questions": [
            {
                "id": q.id,
                "topic_id": q.topic_id,
                "question_text": q.question_text,
                "options": q.options,
                "difficulty": q.difficulty,
            }
            for q in questions
        ],
    }
