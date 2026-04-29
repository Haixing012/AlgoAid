from typing import Optional, List
from fastapi import APIRouter, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models.user import User
from app.auth.deps import get_optional_user
from app.services.assessment_service import evaluate_knowledge, get_assessment_history

router = APIRouter(prefix="/api/assessment", tags=["AI 评估"])


@router.post("/evaluate")
async def create_assessment(
    session_id: str = Body(...),
    topic_id: int = Body(...),
    correct_count: int = Body(...),
    total: int = Body(...),
    results: List[dict] = Body(...),
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    result = await evaluate_knowledge(
        topic_id=topic_id,
        session_id=session_id,
        correct_count=correct_count,
        total=total,
        results=results,
        db=db,
        user_id=user.id if user else None,
    )
    return result


@router.get("/history")
async def assessment_history(
    topic_id: Optional[int] = None,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    records = await get_assessment_history(topic_id, db, user_id=user.id if user else None)
    return {"records": records}
