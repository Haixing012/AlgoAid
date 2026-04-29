import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.mysql import JSON
from datetime import datetime
from app.models.base import Base


class ErrorNotebook(Base):
    __tablename__ = "error_notebook"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("topics.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("users.id"), nullable=True, comment="用户ID")
    question_text: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="题目文本")
    options: Mapped[dict] = mapped_column(JSON, nullable=False, comment="选项 JSON")
    correct_answer: Mapped[str] = mapped_column(sa.String(10), nullable=False, comment="正确答案")
    user_answer: Mapped[str] = mapped_column(sa.String(10), nullable=False, comment="用户错误答案")
    error_reason: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="错误原因")
    error_count: Mapped[int] = mapped_column(sa.Integer, default=1, comment="错误次数")
    last_error_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())
    created_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())
