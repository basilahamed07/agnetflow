import sys
from pathlib import Path

from sqlalchemy import select

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.security import get_password_hash
from app.db.init_db import init_db
from app.db.session import SessionLocal
from app.models.user import User


def main() -> None:
    init_db()
    with SessionLocal() as db:
        email = input("Admin email: ").strip()
        password = input("Admin password: ").strip()
        name = input("Admin full name: ").strip() or "Admin"
        existing = db.scalar(select(User).where(User.email == email))
        if existing:
            print("Admin already exists")
            return
        db.add(
            User(
                email=email,
                full_name=name,
                hashed_password=get_password_hash(password),
                role="admin",
                skills=["management"],
            )
        )
        db.commit()
    print("Admin created")


if __name__ == "__main__":
    main()
