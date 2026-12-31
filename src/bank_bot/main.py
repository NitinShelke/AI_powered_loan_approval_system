"""Main FastAPI application."""

from fastapi import FastAPI

from bank_bot.api.routes.chat import router as chat_router
from bank_bot.core.middleware import correlation_id_middleware

app = FastAPI(
    title="Agentic Banking Chatbot",
    description="Enterprise multi-agent banking chatbot API",
    version="1.0.0",
)

app.middleware("http")(correlation_id_middleware)

app.include_router(
    chat_router,
    prefix="/api/v1",
    tags=["Chat"],
)


@app.get("/health", tags=["Health"])
async def health_check() -> dict:
    """Return application health status."""
    return {
        "status": "healthy",
        "service": "agentic-banking-chatbot",
    }
