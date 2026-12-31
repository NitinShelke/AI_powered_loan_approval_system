"""Middleware for request tracking."""

from uuid import uuid4

from fastapi import Request


async def correlation_id_middleware(  # noqa: ANN201
    request: Request,
    call_next,  # noqa: ANN001
):
    """Attach a unique correlation ID to each request."""
    correlation_id = request.headers.get("X-Correlation-ID") or str(uuid4())

    request.state.correlation_id = correlation_id

    response = await call_next(request)

    response.headers["X-Correlation-ID"] = correlation_id

    return response
