import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.mysql import JSON
from datetime import datetime
from app.models.base import Base


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("topics.id"), nullable=False)
    session_id: Mapped[str] = mapped_column(sa.String(64), nullable=False, comment="会话ID")
    question_text: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="题目文本")
    options: Mapped[dict] = mapped_column(JSON, nullable=False, comment="选项 JSON {A:文本,B:文本,C:文本,D:文本}")
    correct_answer: Mapped[str] = mapped_column(sa.String(10), nullable=False, comment="正确答案 A/B/C/D")
    explanation: Mapped[str] = mapped_column(sa.Text, nullable=False, comment="正确解析")
    difficulty: Mapped[str] = mapped_column(sa.String(20), default="beginner", comment="难度")
    bank_question_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("question_bank.id"), nullable=True, comment="关联题库ID")
    created_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())


class UserAnswer(Base):
    __tablename__ = "user_answers"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    question_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("quiz_questions.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("users.id"), nullable=True, comment="用户ID")
    selected_answer: Mapped[str] = mapped_column(sa.String(10), nullable=False, comment="用户选择的答案")
    is_correct: Mapped[bool] = mapped_column(sa.Boolean, nullable=False, comment="是否正确")
    session_id: Mapped[str] = mapped_column(sa.String(64), nullable=False, comment="会话ID")
    created_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())
