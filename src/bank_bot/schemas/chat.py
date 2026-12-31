"""Pydantic schemas for chatbot API requests and responses."""

from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    """Represent an incoming chatbot request."""

    model_config = ConfigDict(extra="forbid")

    session_id: str = Field(
        min_length=1,
        max_length=100,
    )

    message: str = Field(
        min_length=1,
        max_length=4000,
    )


class ChatResponse(BaseModel):
    """Represent the chatbot API response."""

    request_id: str
    session_id: str
    status: str
    message: str
