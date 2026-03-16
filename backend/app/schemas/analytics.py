from pydantic import BaseModel


class AnalyticsOverview(BaseModel):
    total_projects: int
    total_documents: int
    total_requirements: int
    completed_requirements: int
    in_progress_requirements: int
    duplicate_candidates: int
    documents_processed: int
    extraction_accuracy: float


class DeveloperMetric(BaseModel):
    developer_id: int
    name: str
    total_assigned: int
    completed: int
    in_progress: int
    blocked: int
    completion_rate: float
    current_workload: int
    skills: list[str]
