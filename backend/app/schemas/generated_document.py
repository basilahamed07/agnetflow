from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class GenerateDocumentRequest(BaseModel):
    submission_id: int
    template_id: int
    selected_item_ids: list[int] = Field(min_length=1, max_length=5)


class GeneratedDocumentResponse(BaseModel):
    id: int
    submission_id: int
    template_id: int
    generated_by: int
    selected_item_ids: list[int]
    status: str
    file_path: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
