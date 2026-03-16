from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api.deps import DBSession, get_current_user
from app.models.comment import Comment
from app.models.duplicate_candidate import DuplicateCandidate
from app.models.progress_update import ProgressUpdate
from app.models.requirement import Requirement
from app.models.user import User
from app.schemas.requirement import (
    DuplicateWarning,
    RequirementAssign,
    RequirementCreate,
    RequirementList,
    RequirementRecommendations,
    RequirementResponse,
    RequirementUpdate,
)
from app.services.ai.developer_matcher import recommend_developers
from app.services.requirement_service import assign_requirement, create_requirement, update_requirement

router = APIRouter()


@router.get("", response_model=RequirementList)
def list_requirements(
    db: DBSession,
    _: Annotated[User, Depends(get_current_user)],
    project_id: int | None = Query(default=None),
    status_filter: str | None = Query(default=None, alias="status"),
) -> RequirementList:
    query = select(Requirement).options(selectinload(Requirement.duplicate_candidates))
    if project_id:
        query = query.where(Requirement.project_id == project_id)
    if status_filter:
        query = query.where(Requirement.status == status_filter)

    items = db.scalars(query.order_by(Requirement.created_at.desc())).all()
    responses = [_to_requirement_response(db, item) for item in items]
    return RequirementList(total=len(responses), items=responses)


@router.post("", response_model=RequirementResponse, status_code=status.HTTP_201_CREATED)
def add_requirement(
    payload: RequirementCreate,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> RequirementResponse:
    requirement, duplicate = create_requirement(db, payload, current_user.id)
    response = RequirementResponse.model_validate(requirement)
    return response.model_copy(update={"potential_duplicate": duplicate})


@router.get("/{requirement_id}", response_model=RequirementResponse)
def get_requirement(
    requirement_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> RequirementResponse:
    requirement = db.get(Requirement, requirement_id)
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    return _to_requirement_response(db, requirement)


@router.put("/{requirement_id}", response_model=RequirementResponse)
def edit_requirement(
    requirement_id: int,
    payload: RequirementUpdate,
    db: DBSession,
    _: Annotated[User, Depends(get_current_user)],
) -> RequirementResponse:
    requirement = db.get(Requirement, requirement_id)
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    requirement = update_requirement(db, requirement, payload)
    return _to_requirement_response(db, requirement)


@router.post("/{requirement_id}/assign", response_model=RequirementResponse)
def assign(
    requirement_id: int,
    payload: RequirementAssign,
    db: DBSession,
    _: Annotated[User, Depends(get_current_user)],
) -> RequirementResponse:
    requirement = db.get(Requirement, requirement_id)
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    try:
        requirement = assign_requirement(db, requirement, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return _to_requirement_response(db, requirement)


@router.get("/{requirement_id}/recommend-developers", response_model=list[RequirementRecommendations])
def recommend(
    requirement_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> list[dict]:
    requirement = db.get(Requirement, requirement_id)
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    return recommend_developers(db, requirement)


@router.get("/{requirement_id}/activity")
def requirement_activity(
    requirement_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> dict:
    requirement = db.get(Requirement, requirement_id)
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    updates = db.scalars(
        select(ProgressUpdate)
        .where(ProgressUpdate.requirement_id == requirement_id)
        .order_by(ProgressUpdate.created_at.desc())
    ).all()
    comments = db.scalars(
        select(Comment).where(Comment.requirement_id == requirement_id).order_by(Comment.created_at.desc())
    ).all()
    return {
        "progress_updates": [
            {
                "id": item.id,
                "requirement_id": item.requirement_id,
                "user_id": item.user_id,
                "status": item.status,
                "progress_percent": item.progress_percent,
                "note": item.note,
                "created_at": item.created_at,
            }
            for item in updates
        ],
        "comments": [
            {
                "id": item.id,
                "requirement_id": item.requirement_id,
                "user_id": item.user_id,
                "body": item.body,
                "created_at": item.created_at,
            }
            for item in comments
        ],
    }


def _to_requirement_response(db: DBSession, requirement: Requirement) -> RequirementResponse:
    duplicate = db.scalar(
        select(DuplicateCandidate)
        .where(DuplicateCandidate.requirement_id == requirement.id)
        .order_by(DuplicateCandidate.similarity_score.desc())
    )
    payload = RequirementResponse.model_validate(requirement)
    if not duplicate:
        return payload

    duplicate_req = db.get(Requirement, duplicate.duplicate_requirement_id)
    return payload.model_copy(
        update={
            "potential_duplicate": DuplicateWarning(
                exists=True,
                similar_to=duplicate_req.req_number if duplicate_req else None,
                similarity_score=round(duplicate.similarity_score, 3),
                suggestion=duplicate.suggestion,
            )
        }
    )
