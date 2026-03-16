from sqlalchemy.orm import Session

from app.services.ai.duplicate_detector import find_duplicate_candidate


def run_duplicate_check(db: Session, project_id: int, text: str) -> tuple[list[float], object | None, float]:
    return find_duplicate_candidate(db, project_id, text)
