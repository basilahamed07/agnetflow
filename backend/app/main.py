from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import auth, generated_documents, submissions, templates, users
from app.core.config import settings
from app.db.init_db import init_db, seed_defaults
from app.db.session import SessionLocal
from app.utils.logger import configure_logging


@asynccontextmanager
async def lifespan(_: FastAPI):
    configure_logging()
    init_db()
    with SessionLocal() as db:
        seed_defaults(db)
    settings.documents_path.mkdir(parents=True, exist_ok=True)
    settings.generated_path.mkdir(parents=True, exist_ok=True)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered requirements extraction and management backend.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=f"{settings.api_prefix}/auth", tags=["Authentication"])
app.include_router(users.router, prefix=f"{settings.api_prefix}/users", tags=["Users"])
app.include_router(submissions.router, prefix=f"{settings.api_prefix}/submissions", tags=["Submissions"])
app.include_router(templates.router, prefix=f"{settings.api_prefix}/templates", tags=["Templates"])
app.include_router(
    generated_documents.router,
    prefix=f"{settings.api_prefix}/generated-documents",
    tags=["Generated Documents"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": settings.app_name, "version": settings.app_version}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
