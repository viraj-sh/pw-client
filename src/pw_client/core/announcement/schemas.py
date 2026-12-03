from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Annoucement(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    heading: Optional[str] = Field(default=None)
    announcement: Optional[str] = Field(default=None)
    type: Optional[str] = Field(default=None)
    schedule_time: Optional[str] = Field(default=None)
    use_case: Optional[str] = Field(default=None)
    url: Optional[str] = Field(default=None)
