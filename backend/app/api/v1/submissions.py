from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api.deps import DBSession, get_current_user
from app.models.extracted_item import ExtractedItem
from app.models.submission import Submission
from app.models.user import User
from app.schemas.submission import (
    ExtractedItemResponse,
    SelectItemsRequest,
    SubmissionDetailResponse,
    SubmissionResponse,
)
from app.services.document_processor import extract_text_from_file
from app.services.file_storage import file_storage
from app.services.submission_service import process_submission, select_extracted_items
from app.utils.validators import validate_upload

router = APIRouter()


@router.post("", response_model=SubmissionResponse, status_code=status.HTTP_201_CREATED)
def create_submission(
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
    file: UploadFile | None = File(default=None),
    email_text: str | None = Form(default=None),
    email_subject: str | None = Form(default=None),
) -> Submission:
    if current_user.role != "ba":
        raise HTTPException(status_code=403, detail="Only BA users can create submissions")
    if not file and not (email_text and email_text.strip()):
        raise HTTPException(status_code=400, detail="Provide either a file or email_text")

    raw_text = ""
    original_filename = None
    stored_filename = None
    source_type = "email"

    if file:
        validate_upload(file)
        stored_filename, file_path, _ = file_storage.save_document(file)
        raw_text = extract_text_from_file(file_path)
        original_filename = file.filename
        source_type = "document"
    else:
        raw_text = email_text.strip()

    submission = Submission(
        created_by=current_user.id,
        source_type=source_type,
        original_filename=original_filename,
        stored_filename=stored_filename,
        email_subject=email_subject,
        raw_text=raw_text,
        status="processing",
    )
    db.add(submission)
    db.commit()
    db.refresh(submission)

    return process_submission(db, submission)


@router.get("", response_model=list[SubmissionResponse])
def list_submissions(
    db: DBSession, current_user: Annotated[User, Depends(get_current_user)]
) -> list[Submission]:
    query = select(Submission)
    if current_user.role == "ba":
        query = query.where(Submission.created_by == current_user.id)
    return db.scalars(query.order_by(Submission.created_at.desc())).all()


@router.get("/{submission_id}", response_model=SubmissionDetailResponse)
def get_submission(
    submission_id: int, db: DBSession, current_user: Annotated[User, Depends(get_current_user)]
) -> Submission:
    submission = db.scalar(
        select(Submission)
        .where(Submission.id == submission_id)
        .options(selectinload(Submission.extracted_items))
    )
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    if current_user.role == "ba" and submission.created_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to access this submission")
    return submission


@router.get("/{submission_id}/extracted-items", response_model=list[ExtractedItemResponse])
def get_extracted_items(
    submission_id: int, db: DBSession, current_user: Annotated[User, Depends(get_current_user)]
):
    submission = db.get(Submission, submission_id)
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    if current_user.role == "ba" and submission.created_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to access this submission")
    return submission.extracted_items


@router.post("/{submission_id}/select-items", response_model=list[ExtractedItemResponse])
def select_items(
    submission_id: int,
    payload: SelectItemsRequest,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> list:
    submission = db.get(Submission, submission_id)
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    if current_user.role == "ba" and submission.created_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to update this submission")
    try:
        select_extracted_items(db, submission, payload.item_ids)
        return db.scalars(
            select(ExtractedItem)
            .where(ExtractedItem.submission_id == submission.id)
            .order_by(ExtractedItem.id.asc())
        ).all()
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
