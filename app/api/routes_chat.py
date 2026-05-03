from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_chat_usecase, get_current_user_id
from app.core import errors
from app.schemas.chat import ChatRequest, ChatResponse
from app.usecases.chat import ChatUseCase


router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    user_id: int = Depends(get_current_user_id),
    chat_uc: ChatUseCase = Depends(get_chat_usecase),
):
    try:
        return await chat_uc.ask(user_id=user_id, payload=payload)
    except errors.ExternalServiceError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        )


@router.get("/history")
async def get_history(
    user_id: int = Depends(get_current_user_id),
    chat_uc: ChatUseCase = Depends(get_chat_usecase),
):
    return await chat_uc.get_history(user_id=user_id)


@router.delete("/history")
async def clear_history(
    user_id: int = Depends(get_current_user_id),
    chat_uc: ChatUseCase = Depends(get_chat_usecase),
):
    await chat_uc.clear_history(user_id=user_id)
    return {"status": "history cleared"}