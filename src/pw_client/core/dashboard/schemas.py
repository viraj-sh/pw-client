from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class BatchStats(BaseModel):
    model_config=ConfigDict(frozen=True)
    completed_chapter: Optional[int] = Field(None)
    completed_lectures: Optional[int] = Field(None)
    total_watch_time: Optional[int] = Field(None)
    total_chapters: Optional[int] = Field(None)
    total_lectures: Optional[int] = Field(None)
