import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from app.models.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(sa.String(255), unique=True, nullable=False, comment="邮箱")
    hashed_password: Mapped[str] = mapped_column(sa.String(255), nullable=False, comment="密码哈希")
    knowledge_level: Mapped[str] = mapped_column(sa.String(20), default="beginner", comment="知识等级 beginner/intermediate/advanced")
    created_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())
    updated_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now(), onupdate=sa.func.now())
