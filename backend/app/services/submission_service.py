from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.extracted_item import ExtractedItem
from app.models.submission import Submission
from app.services.ai.extraction_service import extract_requirements


def process_submission(db: Session, submission: Submission) -> Submission:
    try:
        extracted_items = extract_requirements(submission.raw_text)
        for item in extracted_items:
            db.add(
                ExtractedItem(
                    submission_id=submission.id,
                    title=item["title"],
                    description=item["description"],
                    context=item.get("context"),
                    ai_confidence=item.get("ai_confidence"),
                )
            )
        submission.status = "completed"
        submission.extracted_count = len(extracted_items)
        submission.processed_at = datetime.now(timezone.utc)
        submission.error_message = None
        db.add(submission)
        db.commit()
        db.refresh(submission)
        return submission
    except Exception as exc:
        submission.status = "failed"
        submission.error_message = str(exc)[:500]
        db.add(submission)
        db.commit()
        db.refresh(submission)
        return submission


def select_extracted_items(db: Session, submission: Submission, item_ids: list[int]) -> list[ExtractedItem]:
    items = db.scalars(
        select(ExtractedItem).where(ExtractedItem.submission_id == submission.id).order_by(ExtractedItem.id.asc())
    ).all()

    item_map = {item.id: item for item in items}
    if len(item_ids) > 5:
        raise ValueError("You can select at most 5 items")
    if len(set(item_ids)) != len(item_ids):
        raise ValueError("Duplicate item ids are not allowed")
    if any(item_id not in item_map for item_id in item_ids):
        raise ValueError("One or more items do not belong to this submission")

    for item in items:
        item.is_selected = False
        item.selected_order = None

    selected_items: list[ExtractedItem] = []
    for index, item_id in enumerate(item_ids, start=1):
        item = item_map[item_id]
        item.is_selected = True
        item.selected_order = index
        selected_items.append(item)
        db.add(item)

    db.commit()
    return selected_items
