"""Chat API endpoints."""

from fastapi import APIRouter, Request

from bank_bot.schemas.chat import ChatRequest, ChatResponse
from bank_bot.services.chat_service import ChatService

router = APIRouter()

chat_service = ChatService()


@router.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(
    payload: ChatRequest,
    request: Request,
) -> ChatResponse:
    """Receive and process chatbot requests."""
    request_id = request.state.correlation_id

    return await chat_service.process_message(
        request=payload,
        request_id=request_id,
    )
