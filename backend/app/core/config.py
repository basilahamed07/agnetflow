from functools import lru_cache
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Requirements Management System"
    app_version: str = "1.0.0"
    debug: bool = True
    api_prefix: str = "/api/v1"

    database_url: str = "sqlite:///./reqmanager.db"
    secret_key: str = "change-me"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24

    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://localhost:5173",
        ]
    )

    local_storage_path: Path = Path("storage")
    documents_dir_name: str = "documents"
    generated_dir_name: str = "generated"
    max_upload_size_mb: int = 25
    allowed_extensions: list[str] = Field(
        default_factory=lambda: [".pdf", ".docx", ".xlsx", ".txt", ".md", ".eml"]
    )

    azure_openai_api_key: str | None = None
    azure_openai_endpoint: str | None = None
    azure_openai_api_version: str = "2024-02-01"
    azure_openai_chat_deployment: str | None = None
    azure_openai_embedding_deployment: str | None = None
    extraction_chunk_chars: int = 12000
    brd_generation_chunk_chars: int = 18000

    bootstrap_admin_email: str = "admin@example.com"
    bootstrap_admin_password: str = "admin123"
    bootstrap_admin_name: str = "System Admin"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @property
    def documents_path(self) -> Path:
        return self.local_storage_path / self.documents_dir_name

    @property
    def generated_path(self) -> Path:
        return self.local_storage_path / self.generated_dir_name

    @field_validator("debug", mode="before")
    @classmethod
    def parse_debug(cls, value):
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            lowered = value.strip().lower()
            if lowered in {"1", "true", "yes", "on", "debug", "development"}:
                return True
            if lowered in {"0", "false", "no", "off", "release", "production"}:
                return False
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
