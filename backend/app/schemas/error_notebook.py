from typing import List
from pydantic import BaseModel
from datetime import datetime


class ErrorNotebookRead(BaseModel):
    id: int
    topic_id: int
    question_text: str
    options: dict
    correct_answer: str
    user_answer: str
    error_reason: str
    error_count: int
    last_error_at: datetime
    created_at: datetime

    model_config = {"from_attributes": True}


class ErrorReviewResponse(BaseModel):
    errors: List[ErrorNotebookRead]
