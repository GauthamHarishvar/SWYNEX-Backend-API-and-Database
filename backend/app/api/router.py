"""API v1 router aggregator."""

from fastapi import APIRouter

from app.api.routes import assignments, auth, health, issues, users
from app.api.routes.engagement_analytics import (
    analytics_router,
    audit_router,
    feedback_router,
    notifications_router,
)
from app.api.routes.taxonomy import categories_router, locations_router

api_v1_router = APIRouter()
api_v1_router.include_router(health.router)
api_v1_router.include_router(auth.router)
api_v1_router.include_router(users.router)
api_v1_router.include_router(issues.router)
api_v1_router.include_router(assignments.router)
api_v1_router.include_router(categories_router)
api_v1_router.include_router(locations_router)
api_v1_router.include_router(notifications_router)
api_v1_router.include_router(feedback_router)
api_v1_router.include_router(analytics_router)
api_v1_router.include_router(audit_router)
