from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class DuplicateCandidate(Base):
    __tablename__ = "duplicate_candidates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    requirement_id: Mapped[int] = mapped_column(ForeignKey("requirements.id", ondelete="CASCADE"))
    duplicate_requirement_id: Mapped[int] = mapped_column(ForeignKey("requirements.id"))
    similarity_score: Mapped[float] = mapped_column(Float)
    suggestion: Mapped[str] = mapped_column(String(50), default="review")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    requirement = relationship(
        "Requirement",
        foreign_keys=[requirement_id],
        back_populates="duplicate_candidates",
    )
