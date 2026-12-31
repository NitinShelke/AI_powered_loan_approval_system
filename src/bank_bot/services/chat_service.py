"""Application service for chatbot requests."""

from bank_bot.schemas.chat import ChatRequest, ChatResponse


class ChatService:
    """Handle incoming chatbot requests."""

    async def process_message(
        self,
        request: ChatRequest,
        request_id: str,
    ) -> ChatResponse:
        """Process a customer chatbot message."""
        # Coordinator Agent will be integrated later.

        return ChatResponse(
            request_id=request_id,
            session_id=request.session_id,
            status="accepted",
            message=(
                "Your request has been received. "
                "Agent orchestration is coming in a "
                "subsequent module."
            ),
        )
