import sys
from pathlib import Path

from sqlalchemy import select

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.security import get_password_hash
from app.db.init_db import init_db, seed_defaults
from app.db.session import SessionLocal
from app.models.template import Template
from app.models.user import User


def main() -> None:
    init_db()
    with SessionLocal() as db:
        seed_defaults(db)
        ba_user = db.scalar(select(User).where(User.email == "ba@example.com"))
        if not ba_user:
            db.add(
                User(
                    email="ba@example.com",
                    full_name="BA Demo",
                    hashed_password=get_password_hash("ba12345"),
                    role="ba",
                )
            )
        template = db.scalar(select(Template).where(Template.name == "Email Summary Template"))
        if not template:
            db.add(
                Template(
                    name="Email BRD Template",
                    description="BRD-oriented template for selected extracted items",
                    body="{{ brd_content }}",
                    is_default=False,
                )
            )
        db.commit()
    print("Seed data loaded")


if __name__ == "__main__":
    main()
