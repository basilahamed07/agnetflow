from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    description: str | None = None
    status: str = "active"


class ProjectResponse(ProjectCreate):
    id: int
    owner_id: int | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
