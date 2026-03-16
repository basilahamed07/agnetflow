from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select

from app.api.deps import DBSession, get_current_user, require_roles
from app.core.config import settings
from app.core.security import create_access_token, get_password_hash, verify_password
from app.models.user import User
from app.schemas.token import Token
from app.schemas.user import UserCreate, UserResponse

router = APIRouter()
SUPPORTED_ROLES = {"admin", "ba"}


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles("admin"))],
)
def register(
    payload: UserCreate,
    db: DBSession,
    _: Annotated[User, Depends(get_current_user)],
) -> User:
    existing = db.scalar(select(User).where(User.email == payload.email))
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    if payload.role != "ba":
        raise HTTPException(status_code=400, detail="Only BA users can be created here")

    user = User(
        email=payload.email,
        full_name=payload.full_name,
        hashed_password=get_password_hash(payload.password),
        role=payload.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=Token)
def login(
    db: DBSession, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Token:
    user = db.scalar(select(User).where(User.email == form_data.username))
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    if user.role not in SUPPORTED_ROLES:
        raise HTTPException(
            status_code=403,
            detail="This account belongs to a legacy role and cannot access the simplified workspace",
        )

    token = create_access_token(
        user.email, expires_delta=timedelta(minutes=settings.access_token_expire_minutes)
    )
    return Token(access_token=token)


@router.get("/me", response_model=UserResponse)
def me(current_user: Annotated[User, Depends(get_current_user)]) -> User:
    if current_user.role not in SUPPORTED_ROLES:
        raise HTTPException(
            status_code=403,
            detail="This account belongs to a legacy role and cannot access the simplified workspace",
        )
    return current_user
