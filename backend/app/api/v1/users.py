from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select

from app.api.deps import DBSession, get_current_user, require_roles
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate

router = APIRouter()
SUPPORTED_ROLES = ("admin", "ba")


@router.get("", response_model=list[UserResponse], dependencies=[Depends(require_roles("admin"))])
def list_users(db: DBSession, _: Annotated[User, Depends(get_current_user)]) -> list[User]:
    statement = (
        select(User)
        .where(User.role.in_(SUPPORTED_ROLES))
        .order_by(User.created_at.desc())
    )
    return db.scalars(statement).all()


@router.put("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_roles("admin"))])
def update_user(
    user_id: int,
    payload: UserUpdate,
    db: DBSession,
    _: Annotated[User, Depends(get_current_user)],
) -> User:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
