from __future__ import annotations

from collections import Counter

from openai import AzureOpenAI
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.document import Document
from app.models.project import Project
from app.models.requirement import Requirement
from app.models.user import User


def answer_question(
    db: Session,
    *,
    user: User,
    message: str,
    project_id: int | None = None,
) -> dict:
    context = _build_context(db, user=user, project_id=project_id)
    answer = _azure_answer(message=message, context=context, role=user.role) or _fallback_answer(
        message=message,
        context=context,
        role=user.role,
    )
    return {
        "answer": answer,
        "suggestions": _suggestions_for_role(user.role),
    }


def _build_context(db: Session, *, user: User, project_id: int | None) -> dict:
    project_query = select(Project)
    if project_id:
        project_query = project_query.where(Project.id == project_id)
    projects = db.scalars(project_query.order_by(Project.created_at.desc())).all()

    document_query = select(Document)
    requirement_query = select(Requirement)
    if project_id:
        document_query = document_query.where(Document.project_id == project_id)
        requirement_query = requirement_query.where(Requirement.project_id == project_id)

    documents = db.scalars(document_query.order_by(Document.created_at.desc())).all()
    requirements = db.scalars(requirement_query.order_by(Requirement.updated_at.desc())).all()

    my_tasks = []
    if user.role == "developer":
        my_tasks = [item for item in requirements if item.assigned_to == user.id]

    category_counts = Counter(item.category for item in requirements if item.category)
    status_counts = Counter(item.status for item in requirements if item.status)
    top_requirements = [
        {
            "req_number": item.req_number,
            "title": item.title,
            "status": item.status,
            "priority": item.priority,
        }
        for item in requirements[:8]
    ]

    assigned_query = select(func.count(Requirement.id)).where(Requirement.assigned_to.is_not(None))
    if project_id:
        assigned_query = assigned_query.where(Requirement.project_id == project_id)

    return {
        "project_name": projects[0].name if len(projects) == 1 else None,
        "project_count": len(projects),
        "document_count": len(documents),
        "processing_documents": len([item for item in documents if item.status == "processing"]),
        "requirement_count": len(requirements),
        "completed_requirements": status_counts.get("completed", 0),
        "blocked_requirements": status_counts.get("blocked", 0),
        "draft_requirements": status_counts.get("draft", 0),
        "in_progress_requirements": status_counts.get("in_progress", 0),
        "top_categories": category_counts.most_common(3),
        "top_requirements": top_requirements,
        "developer_task_count": len(my_tasks),
        "developer_open_tasks": len([item for item in my_tasks if item.status != "completed"]),
        "assigned_requirements": db.scalar(assigned_query) or 0,
    }


def _azure_answer(*, message: str, context: dict, role: str) -> str | None:
    if (
        not settings.azure_openai_api_key
        or not settings.azure_openai_endpoint
        or not settings.azure_openai_chat_deployment
    ):
        return None

    prompt = f"""You are an AI assistant inside a requirements management system.
User role: {role}
Workspace context: {context}

Answer the user's question using only the provided context.
Keep the answer concise and operational. If the question asks for data not in context, say so plainly.
Question: {message}
"""

    try:
        client = AzureOpenAI(
            api_key=settings.azure_openai_api_key,
            api_version=settings.azure_openai_api_version,
            azure_endpoint=settings.azure_openai_endpoint,
        )
        response = client.chat.completions.create(
            model=settings.azure_openai_chat_deployment,
            temperature=0.2,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content or None
    except Exception:
        return None


def _fallback_answer(*, message: str, context: dict, role: str) -> str:
    text = message.lower()

    if "summary" in text or "status" in text or "overview" in text:
        project_scope = context["project_name"] or f'{context["project_count"]} projects'
        return (
            f"Current scope covers {project_scope}, {context['document_count']} documents, and "
            f"{context['requirement_count']} requirements. "
            f"{context['completed_requirements']} are completed, {context['in_progress_requirements']} are in progress, "
            f"and {context['blocked_requirements']} are blocked."
        )

    if "document" in text or "upload" in text or "extract" in text:
        return (
            f"There are {context['document_count']} documents in scope and "
            f"{context['processing_documents']} still processing. After upload, review extracted "
            f"requirements in the Documents page, confirm the suggested topic and summary, then select the requirements to keep."
        )

    if "requirement" in text or "select" in text:
        top_items = ", ".join(item["req_number"] for item in context["top_requirements"][:3])
        if not top_items:
            top_items = "no extracted requirements yet"
        return (
            f"There are {context['requirement_count']} requirements available. "
            f"Top items in the current context are {top_items}. "
            f"Use the Requirements page to approve status, assign owners, and adjust estimates."
        )

    if "task" in text or "developer" in text or "workload" in text:
        if role == "developer":
            return (
                f"You currently have {context['developer_task_count']} assigned requirements and "
                f"{context['developer_open_tasks']} still open. Update progress from the Tasks page so blockers and completion are visible."
            )
        return (
            f"{context['assigned_requirements']} requirements are assigned. "
            f"{context['blocked_requirements']} are blocked, so those should be reviewed first."
        )

    if "priority" in text or "risk" in text or "blocked" in text:
        categories = ", ".join(category for category, _ in context["top_categories"]) or "no dominant categories yet"
        return (
            f"The main categories in scope are {categories}. "
            f"There are {context['blocked_requirements']} blocked items and {context['draft_requirements']} draft requirements still needing BA review."
        )

    return (
        "Ask me for a project summary, document extraction status, requirement selection guidance, "
        "or developer workload. I answer from the live workspace data currently loaded in the backend."
    )


def _suggestions_for_role(role: str) -> list[str]:
    if role == "admin":
        return [
            "Give me a project summary",
            "Where are the delivery risks?",
            "How many requirements are still draft?",
        ]
    if role == "ba":
        return [
            "What should I review after document upload?",
            "Summarize the extracted requirements",
            "Which items still need approval?",
        ]
    return [
        "Summarize my assigned tasks",
        "Do I have any blocked work?",
        "What should I finish next?",
    ]
