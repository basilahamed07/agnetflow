from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.requirement import Requirement
from app.services.ai.embeddings_service import cosine_similarity, generate_embedding
from app.utils.milvus_client import milvus_store


def find_duplicate_candidate(
    db: Session, project_id: int, text: str
) -> tuple[list[float], Requirement | None, float]:
    embedding = generate_embedding(text)

    matched_requirement_id, milvus_score = milvus_store.search_similar(
        project_id=project_id,
        embedding=embedding,
    )
    if matched_requirement_id and milvus_score >= settings.duplicate_threshold:
        matched_requirement = db.get(Requirement, matched_requirement_id)
        if matched_requirement:
            return embedding, matched_requirement, milvus_score

    requirements = db.scalars(
        select(Requirement).where(
            Requirement.project_id == project_id, Requirement.embedding.is_not(None)
        )
    ).all()

    best_match: Requirement | None = None
    best_score = 0.0
    for requirement in requirements:
        score = cosine_similarity(embedding, requirement.embedding or [])
        if score > best_score:
            best_match = requirement
            best_score = score
    if best_score >= settings.duplicate_threshold:
        return embedding, best_match, best_score
    return embedding, None, best_score
