from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.requirement import Requirement
from app.models.user import User


def recommend_developers(db: Session, requirement: Requirement) -> list[dict]:
    developers = db.scalars(select(User).where(User.role == "developer", User.is_active.is_(True))).all()
    if not developers:
        return []

    text = f"{requirement.title} {requirement.description} {requirement.category}".lower()
    results: list[dict] = []
    for developer in developers:
        current_tasks = db.scalar(
            select(func.count(Requirement.id)).where(
                Requirement.assigned_to == developer.id,
                Requirement.status.in_(["assigned", "in_progress", "blocked"]),
            )
        ) or 0
        completed = db.scalar(
            select(func.count(Requirement.id)).where(
                Requirement.assigned_to == developer.id,
                Requirement.status == "completed",
            )
        ) or 0
        matched_skills = [skill for skill in developer.skills or [] if skill.lower() in text]
        skill_match = min(len(matched_skills) / max(len(developer.skills or []), 1), 1.0)
        availability = max(developer.workload_capacity - current_tasks * 20, 0)
        performance = min(completed / max(completed + current_tasks, 1), 1.0)
        similar_history = 1.0 if requirement.category.lower() in [skill.lower() for skill in developer.skills or []] else 0.3
        score = (
            skill_match * 0.4
            + (availability / 100) * 0.3
            + performance * 0.2
            + similar_history * 0.1
        )
        results.append(
            {
                "developer_id": developer.id,
                "name": developer.full_name,
                "match_score": round(score, 3),
                "skills": developer.skills or [],
                "availability": availability,
                "current_tasks": current_tasks,
            }
        )

    return sorted(results, key=lambda item: item["match_score"], reverse=True)
