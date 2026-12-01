"""Health check endpoint."""

from fastapi import APIRouter

from app.core.config import get_settings
from app.database.mongodb import mongo_manager
from app.schemas.common import HealthResponse

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Service and database health check",
)
def health_check() -> HealthResponse:
    """Report API readiness and whether MongoDB responds to ping."""
    settings = get_settings()
    db_status = "connected" if mongo_manager.ping() else "unreachable"
    return HealthResponse(
        status="ok",
        service=settings.app_name,
        version=settings.app_version,
        database=db_status,
    )
