from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BRDGenerateRequest(BaseModel):
    project_id: int
    template_id: int | None = None
    version: str = "v1.0"
    include_status: list[str] = ["approved", "assigned", "in_progress", "completed"]
    format: str = "md"


class BRDResponse(BaseModel):
    id: int
    project_id: int
    template_id: int | None
    generated_by: int
    version: str
    format: str
    status: str
    include_status: list[str]
    file_path: str | None
    error_message: str | None
    created_at: datetime
    completed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
