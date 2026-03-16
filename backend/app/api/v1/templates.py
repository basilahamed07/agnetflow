from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession, get_current_user, require_roles
from app.models.template import Template
from app.models.user import User
from app.schemas.template import TemplateCreate, TemplateResponse, TemplateUpdate

router = APIRouter()


@router.get("", response_model=list[TemplateResponse])
def list_templates(
    db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> list[Template]:
    return db.scalars(select(Template).order_by(Template.id.desc())).all()


@router.post("", response_model=TemplateResponse, status_code=status.HTTP_201_CREATED)
def create_template(
    payload: TemplateCreate,
    db: DBSession,
    _: Annotated[User, Depends(require_roles("admin"))],
) -> Template:
    if payload.is_default:
        _unset_default_templates(db)
    template = Template(**payload.model_dump())
    db.add(template)
    db.commit()
    db.refresh(template)
    return template


@router.put("/{template_id}", response_model=TemplateResponse)
def update_template(
    template_id: int,
    payload: TemplateUpdate,
    db: DBSession,
    _: Annotated[User, Depends(require_roles("admin"))],
) -> Template:
    template = db.get(Template, template_id)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")
    updates = payload.model_dump(exclude_unset=True)
    if updates.get("is_default"):
        _unset_default_templates(db)
    for field, value in updates.items():
        setattr(template, field, value)
    db.add(template)
    db.commit()
    db.refresh(template)
    return template


@router.delete("/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_template(
    template_id: int,
    db: DBSession,
    _: Annotated[User, Depends(require_roles("admin"))],
) -> None:
    template = db.get(Template, template_id)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")
    db.delete(template)
    db.commit()


def _unset_default_templates(db):
    templates = db.scalars(select(Template).where(Template.is_default.is_(True))).all()
    for template in templates:
        template.is_default = False
        db.add(template)
    db.flush()
