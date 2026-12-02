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
