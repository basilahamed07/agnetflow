import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.db.init_db import init_db, seed_defaults
from app.db.session import SessionLocal


def main() -> None:
    init_db()
    with SessionLocal() as db:
        seed_defaults(db)
    print("Database initialized")


if __name__ == "__main__":
    main()
