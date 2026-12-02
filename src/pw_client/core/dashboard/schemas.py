from typing import Optional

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
