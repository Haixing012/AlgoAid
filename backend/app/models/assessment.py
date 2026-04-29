import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.mysql import JSON
from datetime import datetime
from app.models.base import Base


class AssessmentRecord(Base):
    __tablename__ = "assessment_records"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("topics.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("users.id"), nullable=True, comment="用户ID")
    session_id: Mapped[str] = mapped_column(sa.String(64), nullable=False, comment="会话ID")
    overall_score: Mapped[float] = mapped_column(sa.Float, nullable=False, comment="总体评分 0-100")
    weakness_areas: Mapped[dict] = mapped_column(JSON, nullable=False, comment="薄弱领域列表")
    knowledge_level: Mapped[str] = mapped_column(sa.String(20), nullable=False, comment="知识等级 beginner/intermediate/advanced")
    difficulty: Mapped[str] = mapped_column(sa.String(20), default="beginner", comment="推荐难度")
    assessment_text: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="评估文本")
    created_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())
