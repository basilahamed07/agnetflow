from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import DBSession, get_current_user
from app.models.user import User
from app.schemas.analytics import AnalyticsOverview, DeveloperMetric
from app.services.analytics_service import developer_metrics, overview_metrics

router = APIRouter()


@router.get("/overview", response_model=AnalyticsOverview)
def overview(
    db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> dict:
    return overview_metrics(db)


@router.get("/developers", response_model=list[DeveloperMetric])
def developers(
    db: DBSession, _: Annotated[User, Depends(get_current_user)]
) -> list[dict]:
    return developer_metrics(db)
