import hashlib
import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.mysql import JSON
from datetime import datetime
from app.models.base import Base


class QuestionBank(Base):
    __tablename__ = "question_bank"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("topics.id"), nullable=False)
    question_text: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="题目文本")
    options: Mapped[dict] = mapped_column(JSON, nullable=False, comment="选项 JSON")
    correct_answer: Mapped[str] = mapped_column(sa.String(10), nullable=False, comment="正确答案")
    explanation: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="解析")
    difficulty: Mapped[str] = mapped_column(sa.String(20), default="beginner", comment="难度")
    text_hash: Mapped[str] = mapped_column(sa.String(64), nullable=False, comment="题目文本 hash")
    created_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())

    __table_args__ = (
        sa.UniqueConstraint("topic_id", "text_hash", name="uq_topic_question"),
    )

    @staticmethod
    def compute_hash(topic_id: int, question_text: str) -> str:
        raw = f"{topic_id}:{question_text.strip()}"
        return hashlib.sha256(raw.encode()).hexdigest()
