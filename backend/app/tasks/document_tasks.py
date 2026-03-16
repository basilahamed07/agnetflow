from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.document import Document
from app.schemas.requirement import RequirementCreate
from app.services.ai.extraction_service import extract_requirements
from app.services.document_processor import extract_text_from_file
from app.services.file_storage import file_storage
from app.services.notification_service import notify_user
from app.services.requirement_service import create_requirement


def process_document(db: Session, document_id: int) -> None:
    document = db.get(Document, document_id)
    if not document:
        return

    try:
        path = file_storage.resolve_document(document.stored_filename)
        text = extract_text_from_file(path)
        extracted = extract_requirements(text)

        for item in extracted:
            create_requirement(
                db,
                RequirementCreate(
                    project_id=document.project_id,
                    document_id=document.id,
                    title=item["title"],
                    description=item["description"],
                    acceptance_criteria=item.get("acceptance_criteria", []),
                    category=item.get("category", "functional"),
                    priority=item.get("priority", "medium"),
                    source_page=item.get("source_page"),
                    source_section=item.get("source_section"),
                    notes=None,
                    estimated_hours=None,
                    tags=[],
                ),
                creator_id=document.uploaded_by_id,
            )

        document.status = "completed"
        document.extracted_count = len(extracted)
        document.processed_at = datetime.now(timezone.utc)
        document.error_message = None
        db.add(document)
        db.commit()

        notify_user(
            db,
            document.uploaded_by_id,
            f"Document {document.filename} processed with {len(extracted)} requirements",
            type_="document",
        )
    except Exception as exc:
        document.status = "failed"
        document.error_message = str(exc)[:500]
        db.add(document)
        db.commit()
