import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base


class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(sa.String(100), nullable=False, comment="主题名称")
    slug: Mapped[str] = mapped_column(sa.String(100), unique=True, nullable=False, comment="URL标识")
    description: Mapped[str] = mapped_column(sa.String(500), nullable=False, comment="主题描述")
    icon: Mapped[str] = mapped_column(sa.String(200), nullable=False, comment="图标URL或Emoji")
    sort_order: Mapped[int] = mapped_column(sa.Integer, default=0, comment="排序")
    is_active: Mapped[bool] = mapped_column(sa.Boolean, default=True, comment="是否激活")
