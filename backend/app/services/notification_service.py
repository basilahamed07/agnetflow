from sqlalchemy.orm import Session

from app.models.notification import Notification


def notify_user(db: Session, user_id: int, message: str, type_: str = "info") -> None:
    db.add(Notification(user_id=user_id, message=message, type=type_))
    db.commit()
