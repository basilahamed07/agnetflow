from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import DBSession, get_current_user
from app.models.user import User
from app.schemas.assistant import AssistantChatRequest, AssistantChatResponse
from app.services.assistant_service import answer_question

router = APIRouter()


@router.post("/chat", response_model=AssistantChatResponse)
def chat(
    payload: AssistantChatRequest,
    db: DBSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict:
    return answer_question(
        db,
        user=current_user,
        message=payload.message,
        project_id=payload.project_id,
    )
