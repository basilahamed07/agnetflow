from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api.deps import DBSession, get_current_user
from app.models.document import Document
from app.models.project import Project
from app.models.requirement import Requirement
from app.models.user import User
from app.schemas.document import DocumentResponse, DocumentUploadResponse
from app.schemas.requirement import DuplicateWarning, RequirementResponse
from app.services.file_storage import file_storage
from app.tasks.document_tasks import process_document
from app.utils.validators import validate_upload

router = APIRouter()


@router.post("/upload", response_model=DocumentUploadResponse, status_code=status.HTTP_202_ACCEPTED)
def upload_document(
    background_tasks: BackgroundTasks,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
    file: UploadFile = File(...),
    project_id: int = Form(...),
    document_type: str = Form("general"),
) -> DocumentUploadResponse:
    validate_upload(file)
    project = db.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    stored_filename, _, size_bytes = file_storage.save_document(file)
    document = Document(
        project_id=project_id,
        uploaded_by_id=current_user.id,
        filename=file.filename or stored_filename,
        stored_filename=stored_filename,
        content_type=file.content_type,
        size_bytes=size_bytes,
        document_type=document_type,
        status="processing",
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    background_tasks.add_task(_process_document_task, document.id)
    return DocumentUploadResponse(
        id=document.id,
        filename=document.filename,
        status=document.status,
        message="Document is being processed. You'll be notified when complete.",
    )


def _process_document_task(document_id: int) -> None:
    from app.db.session import SessionLocal

    with SessionLocal() as db:
        process_document(db, document_id)


@router.get("", response_model=list[DocumentResponse])
def list_documents(
    db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> list[Document]:
    return db.scalars(select(Document).order_by(Document.created_at.desc())).all()


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> Document:
    document = db.get(Document, document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@router.get("/{document_id}/requirements")
def get_document_requirements(
    document_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> dict:
    document = db.get(Document, document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    requirements = db.scalars(
        select(Requirement)
        .where(Requirement.document_id == document_id)
        .options(selectinload(Requirement.duplicate_candidates))
        .order_by(Requirement.id.asc())
    ).all()

    items = []
    for requirement in requirements:
        duplicate = next(iter(requirement.duplicate_candidates or []), None)
        payload = RequirementResponse.model_validate(requirement).model_dump()
        if duplicate:
            duplicate_req = db.get(Requirement, duplicate.duplicate_requirement_id)
            payload["potential_duplicate"] = DuplicateWarning(
                exists=True,
                similar_to=duplicate_req.req_number if duplicate_req else None,
                similarity_score=round(duplicate.similarity_score, 3),
                suggestion=duplicate.suggestion,
            ).model_dump()
        items.append(payload)
    return {"document_id": document_id, "requirements": items}
