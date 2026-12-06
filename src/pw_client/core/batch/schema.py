from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class Batches(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    cohort_id: str | None = Field(default=None)
    batch_category_id: str | None = Field(default=None)
    batch_category_ids: list[str] = []
    exam: list[str] = []
    name: str
    slug: str | None = Field(default=None)
    is_purchased: bool | None = Field(default=None)
    is_free: bool | None = Field(default=None)
    is_batch_plus: bool | None = Field(default=None)
    board: str | None = Field(default=None)
    academic_level: str | None = Field(default=None)
    start_date: str | None = Field(default=None)
    end_date: str | None = Field(default=None)
    expiry_date: str | None = Field(default=None)


class Fee(BaseModel):
    model_config = ConfigDict(frozen=True)
    amount: Optional[float] = None
    discount: Optional[float] = None
    total: Optional[float] = None


class TeacherBrief(BaseModel):
    model_config = ConfigDict(frozen=True, populate_by_name=True)
    id: str
    firstName: str
    lastName: Optional[str] = None
    email: Optional[str] = None


class Subject(BaseModel):
    model_config = ConfigDict(frozen=True, populate_by_name=True)
    id: str
    subject: Optional[str] = None
    subject_id: str
    slug: Optional[str] = None
    teachers: List[TeacherBrief] = Field(default_factory=list)
    tag_count: Optional[int] = Field(None)
    batch_id: Optional[str] = Field(None)
    order: Optional[int] = Field(None)
    lecture_count: Optional[int] = Field(None)


class BatchDetail(BaseModel):
    model_config = ConfigDict(frozen=True, populate_by_name=True)
    is_security_enabled: Optional[bool] = Field(None)
    exam_year: Optional[str] = Field(None)
    expiry_days: Optional[int] = Field(None)
    fee: Optional[Fee] = None
    subjects: List[Subject] = Field(default_factory=list)


class SubDetail(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    name: Optional[str] = Field(None)
    slug: Optional[str] = Field(None)
    order: Optional[int] = Field(None)
    notes: Optional[int] = Field(None)
    exercises: Optional[int] = Field(None)
    videos: Optional[int] = Field(None)
    lecture_videos: Optional[int] = Field(None)


class Notes(BaseModel):
    model_config = ConfigDict(frozen=True)
    type: str
    id: str
    status: Optional[str] = Field(None)
    is_dpp_notes: Optional[bool] = Field(None)
    topic: Optional[str] = Field(None)
    note: Optional[str] = Field(None)
    url: Optional[str] = Field(None)
    file_name: Optional[str] = Field(None)
    created_at: Optional[str] = Field(None)


class Lecture(BaseModel):
    model_config = ConfigDict(frozen=True)
    type: str
    id: str
    dpp_count: Optional[int] = Field(None)
    date: Optional[str] = Field(None)
    topic: Optional[str] = Field(None)
    slug: Optional[str] = Field(None)
    status: Optional[str] = Field(None)
    video_id: Optional[str] = Field(None)
    video_name: Optional[str] = Field(None)
    video_url: Optional[str] = Field(None)
    duration: Optional[str] = Field(None)
    is_drm_protectured: Optional[bool] = Field(None)
    find_key: Optional[str] = Field(None)


class Quiz(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    type: str
    order: Optional[int] = Field(None)
    name: Optional[str] = Field(None)
    total_marks: Optional[int] = Field(None)
    total_questions: Optional[int] = Field(None)
    max_duration: Optional[int] = Field(None)
    date: Optional[str] = Field(None)
    tag: Optional[str] = Field(None)
    is_reattempted: Optional[bool] = Field(None)


class DownloadedDocument(BaseModel):
    model_config = ConfigDict(frozen=True)
    url: str
    file_name: str
    path: str
    size_bytes: int
    content_type: Optional[str] = Field(None)
