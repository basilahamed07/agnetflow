from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from jinja2 import Template as JinjaTemplate
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import BRDDocument, Project, Requirement, Template
from app.services.file_storage import file_storage


def generate_brd_file(db: Session, brd_document: BRDDocument) -> BRDDocument:
    project = db.get(Project, brd_document.project_id)
    template = db.get(Template, brd_document.template_id) if brd_document.template_id else db.scalar(
        select(Template).where(Template.is_default.is_(True))
    )
    requirements = db.scalars(
        select(Requirement).where(
            Requirement.project_id == brd_document.project_id,
            Requirement.status.in_(brd_document.include_status),
        )
    ).all()

    if not project or not template:
        brd_document.status = "failed"
        brd_document.error_message = "Project or template not found"
        db.add(brd_document)
        db.commit()
        db.refresh(brd_document)
        return brd_document

    rendered = JinjaTemplate(template.body).render(
        project=project,
        requirements=requirements,
        version=brd_document.version,
    )
    extension = "md" if brd_document.format not in {"pdf", "html"} else brd_document.format
    filename = f"brd_project_{project.id}_{brd_document.version}.{extension}"

    output_path = _persist_brd(filename, rendered, brd_document.format)
    brd_document.file_path = str(output_path.resolve())
    brd_document.status = "completed"
    brd_document.completed_at = datetime.now(timezone.utc)
    db.add(brd_document)
    db.commit()
    db.refresh(brd_document)
    return brd_document


def _persist_brd(filename: str, content: str, format_: str) -> Path:
    if format_ == "html":
        return file_storage.create_generated_file(filename, _markdown_to_html(content))
    return file_storage.create_generated_file(filename, content)


def _markdown_to_html(content: str) -> str:
    lines = []
    for raw_line in content.splitlines():
        line = raw_line.strip()
        if line.startswith("### "):
            lines.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("## "):
            lines.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("# "):
            lines.append(f"<h1>{line[2:]}</h1>")
        elif line.startswith("- "):
            lines.append(f"<li>{line[2:]}</li>")
        elif line:
            lines.append(f"<p>{line}</p>")
    body = "\n".join(lines)
    return f"<html><body>{body}</body></html>"
