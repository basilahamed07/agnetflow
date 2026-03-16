from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from docx import Document as DocxDocument
from jinja2 import StrictUndefined, TemplateError
from jinja2.sandbox import SandboxedEnvironment
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.extracted_item import ExtractedItem
from app.models.generated_document import GeneratedDocument
from app.models.submission import Submission
from app.models.template import Template
from app.services.ai.brd_generation_service import generate_brd_markdown
from app.services.submission_service import select_extracted_items


def generate_document(
    db: Session,
    *,
    submission: Submission,
    template: Template,
    generated_by: int,
    selected_item_ids: list[int],
) -> GeneratedDocument:
    selected_items = select_extracted_items(db, submission, selected_item_ids)
    brd_content = generate_brd_markdown(submission, selected_items)
    context = _build_template_context(submission, selected_items, brd_content)
    try:
        rendered = (
            SandboxedEnvironment(undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
            .from_string(template.body)
            .render(**context)
        )
    except TemplateError as exc:
        raise ValueError(f"Template rendering failed: {exc}") from exc

    file_path = _render_docx(rendered)

    generated_document = GeneratedDocument(
        submission_id=submission.id,
        template_id=template.id,
        generated_by=generated_by,
        selected_item_ids=selected_item_ids,
        status="completed",
        file_path=str(file_path.resolve()),
    )
    db.add(generated_document)
    db.commit()
    db.refresh(generated_document)
    return generated_document


def list_selected_items(db: Session, submission_id: int) -> list[ExtractedItem]:
    return db.scalars(
        select(ExtractedItem)
        .where(ExtractedItem.submission_id == submission_id, ExtractedItem.is_selected.is_(True))
        .order_by(ExtractedItem.selected_order.asc(), ExtractedItem.id.asc())
    ).all()


def _render_docx(content: str):
    settings.generated_path.mkdir(parents=True, exist_ok=True)
    document = DocxDocument()
    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            document.add_paragraph("")
        elif line.startswith("#### "):
            document.add_heading(line[5:], level=4)
        elif line.startswith("### "):
            document.add_heading(line[4:], level=3)
        elif line.startswith("## "):
            document.add_heading(line[3:], level=2)
        elif line.startswith("# "):
            document.add_heading(line[2:], level=1)
        elif line.startswith("- "):
            document.add_paragraph(line[2:], style="List Bullet")
        elif _is_numbered_list_item(line):
            document.add_paragraph(line.split(". ", 1)[1], style="List Number")
        else:
            document.add_paragraph(line)
    destination = settings.generated_path / f"generated_{uuid4().hex}.docx"
    document.save(destination)
    return destination


def _build_template_context(
    submission: Submission,
    selected_items: list[ExtractedItem],
    brd_content: str,
) -> dict[str, Any]:
    source_name = submission.email_subject or submission.original_filename or f"Submission {submission.id}"
    generated_on = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    items = []
    titles = []
    for item in selected_items:
        order = item.selected_order or len(items) + 1
        titles.append(item.title)
        items.append(
            {
                "id": item.id,
                "title": item.title,
                "description": item.description,
                "context": item.context or item.description,
                "selected_order": order,
                "identifier": f"FR-{order:02d}",
                "business_rationale": (
                    f"This requirement supports the business workflow described in the source material by "
                    f"formalizing {item.title.lower()} as an approved outcome."
                ),
                "acceptance_criteria": [
                    f"{item.title} is documented and understandable to business stakeholders.",
                    f"The workflow described by this requirement can be demonstrated during business review.",
                    f"The resulting behavior aligns with the intent captured in: {item.context or item.description}",
                ],
            }
        )

    if titles:
        title_clause = ", ".join(titles[:-1]) + (f", and {titles[-1]}" if len(titles) > 1 else titles[0])
        executive_summary = (
            f"This business requirements document consolidates the selected priorities from {source_name}. "
            f"It focuses on {title_clause} and provides a structured baseline for review and approval."
        )
    else:
        executive_summary = (
            f"This business requirements document was generated from {source_name}. "
            "No requirement items were selected at the time of generation."
        )

    assumptions = [
        "The selected items represent the highest-priority needs from the uploaded source.",
        "Detailed UI, API, and implementation design will be handled in subsequent technical documents.",
        "Stakeholder review will refine wording, ownership, and release scope before development begins.",
    ]

    return {
        "submission": submission,
        "items": items,
        "document_title": f"Business Requirements Document - {source_name}",
        "source_name": source_name,
        "generated_on": generated_on,
        "generated_at": generated_on,
        "selected_count": len(items),
        "source_excerpt": submission.raw_text[: settings.brd_generation_chunk_chars],
        "brd_content": brd_content,
        "executive_summary": executive_summary,
        "business_objectives": [item["title"] for item in items],
        "assumptions": assumptions,
        # Backward-compatible alias for older templates that still reference "project".
        "project": {
            "name": source_name,
            "summary": executive_summary,
            "source_type": submission.source_type,
            "submission_id": submission.id,
        },
    }


def _is_numbered_list_item(line: str) -> bool:
    if ". " not in line:
        return False
    prefix, _ = line.split(". ", 1)
    return prefix.isdigit()
