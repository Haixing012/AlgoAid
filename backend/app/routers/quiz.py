from typing import Dict
from fastapi import APIRouter, Depends, Body
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.quiz import QuizSubmitRequest
from app.services.quiz_service import generate_questions, submit_answers
from app.services.assessment_service import evaluate_knowledge

router = APIRouter(prefix="/api/quiz", tags=["答题引擎"])


@router.post("/generate/{topic_slug}")
async def generate_quiz(
    topic_slug: str,
    difficulty: str = "beginner",
    db: AsyncSession = Depends(get_db),
):
    """生成 5 道题目，SSE 流式返回"""
    return StreamingResponse(
        generate_questions(topic_slug, difficulty, db),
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
):
    """提交答案并评分"""
    result = await submit_answers(body.session_id, body.answers, db)
    return result


@router.post("/submit-and-evaluate")
async def submit_and_evaluate(
    session_id: str = Body(...),
    topic_id: int = Body(...),
    answers: Dict[int, str] = Body(...),
    db: AsyncSession = Depends(get_db),
):
    """提交答案、评分并生成 AI 评估"""
    result = await submit_answers(session_id, answers, db)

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
