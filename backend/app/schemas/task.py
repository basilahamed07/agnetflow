from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.requirement import RequirementResponse


class ProgressUpdateCreate(BaseModel):
    status: str
    progress_percent: int
    note: str | None = None


class ProgressUpdateResponse(BaseModel):
    id: int
    requirement_id: int
    user_id: int
    status: str
    progress_percent: int
    note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DeveloperTaskResponse(BaseModel):
    requirement: RequirementResponse
    latest_progress: ProgressUpdateResponse | None = None
