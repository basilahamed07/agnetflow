from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_password_hash
from app.db.base import Base
from app.db.session import engine
from app.models import Template, User

DEFAULT_TEMPLATE = """{{ brd_content }}"""


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
    _apply_lightweight_migrations()


def _apply_lightweight_migrations() -> None:
    with engine.begin() as connection:
        columns = {
            row[1]
            for row in connection.exec_driver_sql("PRAGMA table_info(extracted_items)").fetchall()
        }
        if "context" not in columns:
            connection.exec_driver_sql("ALTER TABLE extracted_items ADD COLUMN context TEXT")


def seed_defaults(db: Session) -> None:
    admin = db.scalar(select(User).where(User.email == settings.bootstrap_admin_email))
    if not admin:
        admin = User(
            email=settings.bootstrap_admin_email,
            full_name=settings.bootstrap_admin_name,
            hashed_password=get_password_hash(settings.bootstrap_admin_password),
            role="admin",
        )
        db.add(admin)

    for existing_template in db.scalars(select(Template).where(Template.is_default.is_(True))).all():
        existing_template.is_default = False
        db.add(existing_template)

    legacy_email_template = db.scalar(
        select(Template).where(
            or_(
                Template.name == "Email Summary Template",
                Template.name == "Email BRD Template",
            )
        )
    )
    if legacy_email_template:
        legacy_email_template.name = "Email BRD Template"
        legacy_email_template.description = "BRD-oriented template for email and document submissions"
        legacy_email_template.body = DEFAULT_TEMPLATE
        legacy_email_template.is_default = False
        db.add(legacy_email_template)

    template = db.scalar(
        select(Template).where(
            or_(
                Template.name == "Default Summary Template",
                Template.name == "Default BRD Template",
            )
        )
    )
    if not template:
        db.add(
            Template(
                name="Default BRD Template",
                description="Structured BRD template for selected extracted items",
                body=DEFAULT_TEMPLATE,
                is_default=True,
            )
        )
    else:
        template.name = "Default BRD Template"
        template.description = "Structured BRD template for selected extracted items"
        template.body = DEFAULT_TEMPLATE
        template.is_default = True
        db.add(template)

    db.commit()
