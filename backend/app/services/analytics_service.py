from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.duplicate_candidate import DuplicateCandidate
from app.models.project import Project
from app.models.requirement import Requirement
from app.models.user import User


def overview_metrics(db: Session) -> dict:
    total_projects = db.scalar(select(func.count(Project.id))) or 0
    total_documents = db.scalar(select(func.count(Document.id))) or 0
    total_requirements = db.scalar(select(func.count(Requirement.id))) or 0
    completed_requirements = db.scalar(
        select(func.count(Requirement.id)).where(Requirement.status == "completed")
    ) or 0
    in_progress_requirements = db.scalar(
        select(func.count(Requirement.id)).where(Requirement.status == "in_progress")
    ) or 0
    duplicate_candidates = db.scalar(select(func.count(DuplicateCandidate.id))) or 0
    documents_processed = db.scalar(
        select(func.count(Document.id)).where(Document.status == "completed")
    ) or 0

    return {
        "total_projects": total_projects,
        "total_documents": total_documents,
        "total_requirements": total_requirements,
        "completed_requirements": completed_requirements,
        "in_progress_requirements": in_progress_requirements,
        "duplicate_candidates": duplicate_candidates,
        "documents_processed": documents_processed,
        "extraction_accuracy": round(
            completed_requirements / total_requirements, 2
        ) if total_requirements else 0.0,
    }


def developer_metrics(db: Session) -> list[dict]:
    developers = db.scalars(select(User).where(User.role == "developer")).all()
    results: list[dict] = []
    for developer in developers:
        requirements = db.scalars(
            select(Requirement).where(Requirement.assigned_to == developer.id)
        ).all()
        total = len(requirements)
        completed = len([item for item in requirements if item.status == "completed"])
        in_progress = len([item for item in requirements if item.status == "in_progress"])
        blocked = len([item for item in requirements if item.status == "blocked"])
        results.append(
            {
                "developer_id": developer.id,
                "name": developer.full_name,
                "total_assigned": total,
                "completed": completed,
                "in_progress": in_progress,
                "blocked": blocked,
                "completion_rate": round(completed / total, 2) if total else 0.0,
                "current_workload": min(total * 20, developer.workload_capacity),
                "skills": developer.skills or [],
            }
        )
    return results
