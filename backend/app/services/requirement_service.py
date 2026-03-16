from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.duplicate_candidate import DuplicateCandidate
from app.models.requirement import Requirement
from app.models.user import User
from app.schemas.requirement import RequirementAssign, RequirementCreate, RequirementUpdate
from app.services.ai.duplicate_detector import find_duplicate_candidate
from app.services.notification_service import notify_user
from app.utils.milvus_client import milvus_store


def generate_req_number(db: Session) -> str:
    count = db.scalar(select(func.count(Requirement.id))) or 0
    return f"REQ-{count + 1:04d}"


def create_requirement(
    db: Session, payload: RequirementCreate, creator_id: int
) -> tuple[Requirement, dict | None]:
    combined_text = f"{payload.title}\n{payload.description}"
    embedding, duplicate_requirement, similarity = find_duplicate_candidate(
        db, payload.project_id, combined_text
    )

    requirement = Requirement(
        req_number=generate_req_number(db),
        project_id=payload.project_id,
        document_id=payload.document_id,
        title=payload.title,
        description=payload.description,
        acceptance_criteria=payload.acceptance_criteria,
        category=payload.category,
        priority=payload.priority,
        source_page=payload.source_page,
        source_section=payload.source_section,
        estimated_hours=payload.estimated_hours,
        notes=payload.notes,
        tags=payload.tags,
        created_by=creator_id,
        ai_confidence=None,
        embedding=embedding,
    )
    db.add(requirement)
    db.commit()
    db.refresh(requirement)

    milvus_store.insert_requirement(
        requirement_id=requirement.id,
        project_id=requirement.project_id,
        embedding=embedding,
    )

    duplicate_warning = None
    if duplicate_requirement:
        db.add(
            DuplicateCandidate(
                requirement_id=requirement.id,
                duplicate_requirement_id=duplicate_requirement.id,
                similarity_score=similarity,
                suggestion="merge" if similarity > 0.92 else "review",
            )
        )
        db.commit()
        duplicate_warning = {
            "exists": True,
            "similar_to": duplicate_requirement.req_number,
            "similarity_score": round(similarity, 3),
            "suggestion": "merge" if similarity > 0.92 else "review",
        }

    return requirement, duplicate_warning


def update_requirement(db: Session, requirement: Requirement, payload: RequirementUpdate) -> Requirement:
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(requirement, field, value)
    if requirement.status == "completed" and requirement.completed_at is None:
        requirement.completed_at = datetime.now(timezone.utc)
    db.add(requirement)
    db.commit()
    db.refresh(requirement)
    return requirement


def assign_requirement(db: Session, requirement: Requirement, payload: RequirementAssign) -> Requirement:
    developer = db.get(User, payload.developer_id)
    if not developer or developer.role != "developer":
        raise ValueError("Developer not found")

    requirement.assigned_to = payload.developer_id
    requirement.estimated_hours = payload.estimated_hours or requirement.estimated_hours
    requirement.due_date = payload.due_date
    requirement.assigned_at = datetime.now(timezone.utc)
    requirement.status = "assigned"
    if payload.notes:
        requirement.notes = "\n".join(filter(None, [requirement.notes, payload.notes]))
    db.add(requirement)
    db.commit()
    db.refresh(requirement)

    notify_user(
        db,
        payload.developer_id,
        f"You were assigned {requirement.req_number}: {requirement.title}",
        type_="assignment",
    )
    return requirement
