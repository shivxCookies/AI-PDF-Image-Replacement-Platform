"""
Custom exception hierarchy + FastAPI exception handlers.

Every error response follows the standard envelope defined in the API spec:
    { "success": false, "error": { "code": ..., "message": ..., "details": [...] }, "request_id": ... }

Domain/service-layer code raises these exceptions by *meaning* (NotFoundError,
ValidationError, ...), never by HTTP status code directly — that mapping is
centralized here, once, so business logic stays framework-agnostic (per the
Clean Architecture design: services don't know what an HTTPException is).
"""

from __future__ import annotations

from fastapi import Request, status
from fastapi.responses import JSONResponse


class AppError(Exception):
    """Base class for all application-raised errors."""

    code: str = "INTERNAL_ERROR"
    http_status: int = status.HTTP_500_INTERNAL_SERVER_ERROR

    def __init__(self, message: str, details: list[dict] | None = None) -> None:
        self.message = message
        self.details = details or []
        super().__init__(message)


class ValidationAppError(AppError):
    code = "VALIDATION_ERROR"
    http_status = status.HTTP_400_BAD_REQUEST


class UnauthenticatedError(AppError):
    code = "UNAUTHENTICATED"
    http_status = status.HTTP_401_UNAUTHORIZED


class ForbiddenError(AppError):
    code = "FORBIDDEN"
    http_status = status.HTTP_403_FORBIDDEN


class NotFoundError(AppError):
    code = "NOT_FOUND"
    http_status = status.HTTP_404_NOT_FOUND


class ConflictError(AppError):
    code = "CONFLICT"
    http_status = status.HTTP_409_CONFLICT


class PayloadTooLargeError(AppError):
    code = "PAYLOAD_TOO_LARGE"
    http_status = status.HTTP_413_REQUEST_ENTITY_TOO_LARGE


class UnsupportedMediaTypeError(AppError):
    code = "UNSUPPORTED_MEDIA_TYPE"
    http_status = status.HTTP_415_UNSUPPORTED_MEDIA_TYPE


class UnprocessableEntityError(AppError):
    code = "UNPROCESSABLE_ENTITY"
    http_status = status.HTTP_422_UNPROCESSABLE_ENTITY


class RateLimitedError(AppError):
    code = "RATE_LIMITED"
    http_status = status.HTTP_429_TOO_MANY_REQUESTS


def _error_envelope(request: Request, code: str, message: str, details: list[dict]) -> dict:
    request_id = getattr(request.state, "request_id", None)
    return {
        "success": False,
        "error": {"code": code, "message": message, "details": details},
        "request_id": request_id,
    }


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.http_status,
        content=_error_envelope(request, exc.code, exc.message, exc.details),
    )


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Last-resort handler for anything not explicitly raised as an AppError.
    Logs the real exception server-side but never leaks internals to the client.
    """
    from app.core.logging import get_logger

    get_logger(__name__).exception("Unhandled exception", exc_info=exc)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=_error_envelope(
            request, "INTERNAL_ERROR", "An unexpected error occurred.", []
        ),
    )


def register_exception_handlers(app) -> None:
    """Call once from main.py during app construction."""
    app.add_exception_handler(AppError, app_error_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)
