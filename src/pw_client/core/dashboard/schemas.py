from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class BatchStats(BaseModel):
    model_config = ConfigDict(frozen=True)
    completed_chapter: Optional[int] = Field(None)
    completed_lectures: Optional[int] = Field(None)
    total_watch_time: Optional[int] = Field(None)
    total_chapters: Optional[int] = Field(None)
    total_lectures: Optional[int] = Field(None)


class SubStats(BaseModel):
    model_config = ConfigDict(frozen=True)
    completed_chapter: Optional[int] = Field(None)
    completed_lectures: Optional[int] = Field(None)
    sub_id: Optional[str] = Field(None)
    sub_name: Optional[str] = Field(None)
    total_watch_time: Optional[int] = Field(None)
    total_chapters: Optional[int] = Field(None)
    total_lectures: Optional[int] = Field(None)


class QuizStats(BaseModel):
    model_config = ConfigDict(frozen=True)
    type: Literal["OBJECTIVE", "SUBJECTIVE"]
    relation_id: Optional[str] = Field(None)
    relation_type: Optional[str] = Field(None)
    accuracy: Optional[float] = None
    avg_score: Optional[float] = None
    total_marks: Optional[float] = None
    marks_obtained: Optional[float] = None
    total_questions: Optional[int] = Field(None)
    correct_questions: Optional[int] = Field(None)
    attempt_questions: Optional[int] = Field(None)
    is_result_generated: Optional[bool] = None
    completed_quiz: Optional[int] = Field(None)
    total_quiz: Optional[int] = Field(None)
