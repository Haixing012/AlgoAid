import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from app.models.base import Base


class UserQuestionRecord(Base):
    __tablename__ = "user_question_records"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("users.id"), nullable=False)
    question_id: Mapped[int] = mapped_column(sa.Integer, sa.ForeignKey("question_bank.id"), nullable=False)
    attempt_count: Mapped[int] = mapped_column(sa.Integer, default=1, comment="总作答次数")
    correct_count: Mapped[int] = mapped_column(sa.Integer, default=0, comment="正确次数")
    last_answer_correct: Mapped[bool] = mapped_column(sa.Boolean, default=False, comment="最近一次是否正确")
    first_attempt_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())
    last_attempt_at: Mapped[datetime] = mapped_column(sa.DateTime, default=sa.func.now())

    __table_args__ = (
        sa.UniqueConstraint("user_id", "question_id", name="uq_user_question"),
    )
