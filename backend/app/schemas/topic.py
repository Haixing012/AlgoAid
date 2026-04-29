from typing import Optional
from pydantic import BaseModel, Field


class TopicCreate(BaseModel):
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    description: str = Field(..., max_length=500)
    icon: str = Field(..., max_length=200)
    sort_order: int = 0
    is_active: bool = True


class TopicUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    icon: Optional[str] = None
    sort_order: Optional[int] = None
    is_active: Optional[bool] = None


class TopicRead(BaseModel):
    id: int
    name: str
    slug: str
    description: str
    icon: str
    sort_order: int
    is_active: bool

    model_config = {"from_attributes": True}
