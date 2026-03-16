from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.responses import FileResponse

from app.api.deps import DBSession, get_current_user
from app.models.brd_document import BRDDocument
from app.models.project import Project
from app.models.template import Template
from app.models.user import User
from app.schemas.brd import BRDGenerateRequest, BRDResponse
from app.services.brd_generator import generate_brd_file

router = APIRouter()


@router.post("/generate", response_model=BRDResponse, status_code=status.HTTP_202_ACCEPTED)
def generate_brd(
    payload: BRDGenerateRequest,
    background_tasks: BackgroundTasks,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> BRDDocument:
    if not db.get(Project, payload.project_id):
        raise HTTPException(status_code=404, detail="Project not found")
    if payload.template_id and not db.get(Template, payload.template_id):
        raise HTTPException(status_code=404, detail="Template not found")

    brd_document = BRDDocument(
        project_id=payload.project_id,
        template_id=payload.template_id,
        generated_by=current_user.id,
        version=payload.version,
        format=payload.format,
        include_status=payload.include_status,
        status="generating",
    )
    db.add(brd_document)
    db.commit()
    db.refresh(brd_document)

    background_tasks.add_task(_generate_brd_task, brd_document.id)
    return brd_document


def _generate_brd_task(brd_id: int) -> None:
    from app.db.session import SessionLocal

    with SessionLocal() as db:
        brd_document = db.get(BRDDocument, brd_id)
        if brd_document:
            generate_brd_file(db, brd_document)


@router.get("/{brd_id}", response_model=BRDResponse)
def get_brd(brd_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]) -> BRDDocument:
    brd_document = db.get(BRDDocument, brd_id)
    if not brd_document:
        raise HTTPException(status_code=404, detail="BRD not found")
    return brd_document


@router.get("/{brd_id}/download")
def download_brd(
    brd_id: int, db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> FileResponse:
    brd_document = db.get(BRDDocument, brd_id)
    if not brd_document or not brd_document.file_path:
        raise HTTPException(status_code=404, detail="BRD file not ready")
    return FileResponse(brd_document.file_path, filename=brd_document.file_path.split("/")[-1])
