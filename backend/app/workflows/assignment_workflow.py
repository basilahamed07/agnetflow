from sqlalchemy.orm import Session

from app.models.requirement import Requirement
from app.services.ai.developer_matcher import recommend_developers


def run_assignment_workflow(db: Session, requirement: Requirement) -> list[dict]:
    return recommend_developers(db, requirement)
