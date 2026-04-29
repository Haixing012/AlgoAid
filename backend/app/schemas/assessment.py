from typing import List
from pydantic import BaseModel
from datetime import datetime


class AssessmentRequest(BaseModel):
    session_id: str
    topic_id: int
    correct_count: int
    total: int
    results: List[dict]


class AssessmentRead(BaseModel):
    id: int
    topic_id: int
    session_id: str
    overall_score: float
    weakness_areas: list
    knowledge_level: str
    difficulty: str
    assessment_text: str
    created_at: datetime

    model_config = {"from_attributes": True}


class AssessmentHistory(BaseModel):
    records: List[AssessmentRead]
