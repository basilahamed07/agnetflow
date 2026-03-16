import shutil
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import settings


class LocalFileStorage:
    def __init__(self) -> None:
        settings.documents_path.mkdir(parents=True, exist_ok=True)
        settings.generated_path.mkdir(parents=True, exist_ok=True)

    def save_document(self, upload: UploadFile) -> tuple[str, Path, int]:
        suffix = Path(upload.filename or "").suffix
        stored_filename = f"{uuid4().hex}{suffix}"
        destination = settings.documents_path / stored_filename
        with destination.open("wb") as buffer:
            shutil.copyfileobj(upload.file, buffer)
        size_bytes = destination.stat().st_size
        return stored_filename, destination, size_bytes

    def create_generated_file(self, name: str, content: str) -> Path:
        destination = settings.generated_path / name
        destination.write_text(content, encoding="utf-8")
        return destination

    def resolve_document(self, stored_filename: str) -> Path:
        return settings.documents_path / stored_filename

    def resolve_generated(self, file_path: str) -> Path:
        return Path(file_path)


file_storage = LocalFileStorage()
