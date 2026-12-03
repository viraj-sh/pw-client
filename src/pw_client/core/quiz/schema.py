from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class QuizDetail(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    name: Optional[str] = Field(None)
    total_attempts: Optional[int] = Field(None)
    difficulty_level: str
    slug: Optional[str] = Field(None)
    status: Optional[str] = Field(None)
    student_count: Optional[int] = Field(None)
    student_mapping_id: Optional[str] = Field(None)
    student_mapping_status: Optional[str] = Field(None)
    student_mapping_source: Optional[str] = Field(None)
    tag1: Optional[str] = Field(None)
    tag2: Optional[str] = Field(None)
