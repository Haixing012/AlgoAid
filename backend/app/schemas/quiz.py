from typing import Optional, List, Dict
from pydantic import BaseModel


class QuizQuestionRead(BaseModel):
    id: int
    topic_id: int
    question_text: str
    options: dict
    difficulty: str

    model_config = {"from_attributes": True}


class QuizGenerateResponse(BaseModel):
    session_id: str
    questions: List[QuizQuestionRead]


class QuizSubmitRequest(BaseModel):
    session_id: str
    answers: Dict[int, str]


class AnswerResult(BaseModel):
    question_id: int
    question_text: str
    options: dict
    selected_answer: str
    correct_answer: str
    is_correct: bool
    explanation: str
    error_reason: Optional[str] = None


class QuizSubmitResponse(BaseModel):
    session_id: str
    total: int
    correct_count: int
    results: List[AnswerResult]
