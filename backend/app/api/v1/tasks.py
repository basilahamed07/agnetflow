from datetime import datetime, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession, get_current_user
from app.models.progress_update import ProgressUpdate
from app.models.requirement import Requirement
from app.models.user import User
from app.schemas.task import DeveloperTaskResponse, ProgressUpdateCreate, ProgressUpdateResponse

router = APIRouter()


@router.get("/mine", response_model=list[DeveloperTaskResponse])
def my_tasks(
    db: DBSession, current_user: Annotated[User, Depends(get_current_user)]
) -> list[DeveloperTaskResponse]:
    requirements = db.scalars(
        select(Requirement).where(Requirement.assigned_to == current_user.id).order_by(Requirement.updated_at.desc())
    ).all()
    items: list[DeveloperTaskResponse] = []
    for requirement in requirements:
        latest = db.scalar(
            select(ProgressUpdate)
            .where(ProgressUpdate.requirement_id == requirement.id)
            .order_by(ProgressUpdate.created_at.desc())
        )
        items.append(
            DeveloperTaskResponse(
                requirement=requirement,
                latest_progress=latest,
            )
        )
    return items


@router.post("/{requirement_id}/progress", response_model=ProgressUpdateResponse, status_code=status.HTTP_201_CREATED)
def update_progress(
    requirement_id: int,
    payload: ProgressUpdateCreate,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> ProgressUpdate:
    requirement = db.get(Requirement, requirement_id)
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    if requirement.assigned_to != current_user.id and current_user.role not in {"admin", "ba"}:
        raise HTTPException(status_code=403, detail="Not allowed to update this task")

    update = ProgressUpdate(
        requirement_id=requirement_id,
        user_id=current_user.id,
        status=payload.status,
        progress_percent=payload.progress_percent,
        note=payload.note,
    )
    db.add(update)

    requirement.status = payload.status
    if payload.status == "in_progress" and requirement.started_at is None:
        requirement.started_at = datetime.now(timezone.utc)
    if payload.status == "completed":
        requirement.completed_at = datetime.now(timezone.utc)
        requirement.actual_hours = requirement.actual_hours or requirement.estimated_hours

    db.add(requirement)
    db.commit()
    db.refresh(update)
    return update
