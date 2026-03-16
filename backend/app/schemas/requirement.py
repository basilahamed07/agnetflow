from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class DuplicateWarning(BaseModel):
    exists: bool = False
    similar_to: str | None = None
    similarity_score: float | None = None
    suggestion: str | None = None


class RequirementBase(BaseModel):
    title: str = Field(min_length=3, max_length=500)
    description: str = Field(min_length=10)
    acceptance_criteria: list[str] = []
    category: str = "functional"
    priority: str = "medium"
    estimated_hours: int | None = None
    notes: str | None = None
    tags: list[str] = []


class RequirementCreate(RequirementBase):
    project_id: int
    document_id: int | None = None
    source_page: int | None = None
    source_section: str | None = None


class RequirementUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    acceptance_criteria: list[str] | None = None
    category: str | None = None
    priority: str | None = None
    status: str | None = None
    estimated_hours: int | None = None
    actual_hours: int | None = None
    notes: str | None = None
    tags: list[str] | None = None
    due_date: datetime | None = None


class RequirementAssign(BaseModel):
    developer_id: int
    estimated_hours: int | None = None
    due_date: datetime | None = None
    notes: str | None = None


class RequirementResponse(RequirementBase):
    id: int
    req_number: str
    project_id: int
    document_id: int | None
    status: str
    source_page: int | None
    source_section: str | None
    assigned_to: int | None
    due_date: datetime | None
    assigned_at: datetime | None
    started_at: datetime | None
    completed_at: datetime | None
    created_by: int
    ai_confidence: float | None
    created_at: datetime
    updated_at: datetime
    potential_duplicate: DuplicateWarning | None = None

    model_config = ConfigDict(from_attributes=True)


class RequirementList(BaseModel):
    total: int
    items: list[RequirementResponse]


class RequirementRecommendations(BaseModel):
    developer_id: int
    name: str
    match_score: float
    skills: list[str]
    availability: int
    current_tasks: int
