"""Centralized domain exceptions and FastAPI exception handlers."""

import logging
from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

logger = logging.getLogger(__name__)


class AppException(Exception):
    """Base application exception translated to a uniform JSON error envelope."""

    def __init__(
        self,
        status_code: int,
        code: str,
        message: str,
        details: Any = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.message = message
        self.details = details


class BadRequestException(AppException):
    def __init__(self, message: str, code: str = "BAD_REQUEST", details: Any = None) -> None:
        super().__init__(status.HTTP_400_BAD_REQUEST, code, message, details)


class UnauthorizedException(AppException):
    def __init__(self, message: str = "Authentication required.", code: str = "UNAUTHORIZED") -> None:
        super().__init__(status.HTTP_401_UNAUTHORIZED, code, message)


class ForbiddenException(AppException):
    def __init__(
        self,
        message: str = "You do not have permission to perform this action.",
        code: str = "FORBIDDEN",
    ) -> None:
        super().__init__(status.HTTP_403_FORBIDDEN, code, message)


class NotFoundException(AppException):
    def __init__(self, message: str = "Requested resource not found.", code: str = "NOT_FOUND") -> None:
        super().__init__(status.HTTP_404_NOT_FOUND, code, message)


class ConflictException(AppException):
    def __init__(self, message: str = "Resource already exists.", code: str = "CONFLICT") -> None:
        super().__init__(status.HTTP_409_CONFLICT, code, message)


class NotImplementedFeatureException(AppException):
    """Raised by Task 1 starter placeholders whose persistence is scheduled for later tasks."""

    def __init__(self, feature: str) -> None:
        super().__init__(
            status.HTTP_501_NOT_IMPLEMENTED,
            "NOT_IMPLEMENTED_IN_STARTER",
            f"{feature} is defined in the architecture starter and will be implemented in a subsequent task.",
            details={"module": feature, "stage": "Task 1 Architecture Starter"},
        )


def _error_payload(code: str, message: str, details: Any = None) -> dict[str, Any]:
    return {
        "error": {
            "code": code,
            "message": message,
            "details": details,
        }
    }


def register_exception_handlers(app: FastAPI) -> None:
    """Attach centralized exception handlers to the FastAPI application."""

    @app.exception_handler(AppException)
    async def handle_app_exception(_request: Request, exc: AppException) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content=_error_payload(exc.code, exc.message, exc.details),
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_request: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=_error_payload(
                code="VALIDATION_ERROR",
                message="Request validation failed.",
                details=exc.errors(),
            ),
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(_request: Request, exc: Exception) -> JSONResponse:
        logger.exception("Unhandled server exception: %s", exc)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=_error_payload(
                code="INTERNAL_SERVER_ERROR",
                message="An unexpected internal error occurred.",
            ),
        )
