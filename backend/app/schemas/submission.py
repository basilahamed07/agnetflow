from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SubmissionResponse(BaseModel):
    id: int
    source_type: str
    original_filename: str | None
    email_subject: str | None
    status: str
    extracted_count: int
    error_message: str | None
    created_at: datetime
    processed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class ExtractedItemResponse(BaseModel):
    id: int
    submission_id: int
    title: str
    description: str
    context: str | None
    ai_confidence: float | None
    is_selected: bool
    selected_order: int | None

    model_config = ConfigDict(from_attributes=True)


class SubmissionDetailResponse(SubmissionResponse):
    extracted_items: list[ExtractedItemResponse] = []


class SelectItemsRequest(BaseModel):
    item_ids: list[int] = Field(default_factory=list, max_length=5)
