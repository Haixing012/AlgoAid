from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.database import get_db
from app.models.error_notebook import ErrorNotebook
from app.models.user import User
from app.schemas.error_notebook import ErrorNotebookRead
from app.auth.deps import get_optional_user

router = APIRouter(prefix="/api/errors", tags=["错题本"])


def _filter_by_user(query, user: Optional[User]):
    if user:
        return query.where(ErrorNotebook.user_id == user.id)
    return query.where(ErrorNotebook.user_id.is_(None))


@router.get("", response_model=List[ErrorNotebookRead])
async def list_errors(
    topic_id: Optional[int] = None,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    query = select(ErrorNotebook).order_by(desc(ErrorNotebook.last_error_at))
    if topic_id:
        query = query.where(ErrorNotebook.topic_id == topic_id)
    query = _filter_by_user(query, user)
    query = query.limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/review", response_model=List[ErrorNotebookRead])
async def review_errors(
    limit: int = 5,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    query = (
        select(ErrorNotebook)
        .order_by(desc(ErrorNotebook.error_count), desc(ErrorNotebook.last_error_at))
    )
    query = _filter_by_user(query, user)
    query = query.limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{error_id}", response_model=ErrorNotebookRead)
async def get_error(
    error_id: int,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    query = select(ErrorNotebook).where(ErrorNotebook.id == error_id)
    if user:
        query = query.where(ErrorNotebook.user_id == user.id)
    result = await db.execute(query)
    entry = result.scalar_one_or_none()
    if not entry:
        raise HTTPException(status_code=404, detail="错题不存在")
    return entry


@router.delete("/{error_id}")
async def delete_error(
    error_id: int,
    db: AsyncSession = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    query = select(ErrorNotebook).where(ErrorNotebook.id == error_id)
    if user:
        query = query.where(ErrorNotebook.user_id == user.id)
    result = await db.execute(query)
    entry = result.scalar_one_or_none()
    if not entry:
        raise HTTPException(status_code=404, detail="错题不存在")
    await db.delete(entry)
    await db.commit()
    return {"message": "已删除"}
