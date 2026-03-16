from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse

from app.api.deps import DBSession, get_current_user
from app.models.generated_document import GeneratedDocument
from app.models.submission import Submission
from app.models.template import Template
from app.models.user import User
from app.schemas.generated_document import GenerateDocumentRequest, GeneratedDocumentResponse
from app.services.generated_document_service import generate_document

router = APIRouter()


@router.post("", response_model=GeneratedDocumentResponse, status_code=status.HTTP_201_CREATED)
def create_generated_document(
    payload: GenerateDocumentRequest,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> GeneratedDocument:
    submission = db.get(Submission, payload.submission_id)
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    if current_user.role == "ba" and submission.created_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to generate from this submission")

    template = db.get(Template, payload.template_id)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")

    try:
        return generate_document(
            db,
            submission=submission,
            template=template,
            generated_by=current_user.id,
            selected_item_ids=payload.selected_item_ids,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{generated_document_id}", response_model=GeneratedDocumentResponse)
def get_generated_document(
    generated_document_id: int,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> GeneratedDocument:
    generated_document = db.get(GeneratedDocument, generated_document_id)
    if not generated_document:
        raise HTTPException(status_code=404, detail="Generated document not found")
    if current_user.role == "ba" and generated_document.generated_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to access this document")
    return generated_document


@router.get("/{generated_document_id}/download")
def download_generated_document(
    generated_document_id: int,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> FileResponse:
    generated_document = db.get(GeneratedDocument, generated_document_id)
    if not generated_document or not generated_document.file_path:
        raise HTTPException(status_code=404, detail="Generated document not found")
    if current_user.role == "ba" and generated_document.generated_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to access this document")
    return FileResponse(
        generated_document.file_path,
        filename=generated_document.file_path.split("/")[-1],
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
