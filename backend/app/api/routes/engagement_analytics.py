"""In-app notification, feedback, analytics, and audit log endpoints (Task 1 placeholders)."""

from datetime import datetime
from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import AuthenticatedPrincipal, get_current_user, require_roles
from app.models.enums import UserRole
from app.schemas.analytics import (
    AnalyticsOverviewResponse,
    AuditLogResponse,
    CategoryCountItem,
    FeedbackCreateRequest,
    FeedbackResponse,
    NotificationReadResponse,
    NotificationResponse,
    ResolutionStatisticsResponse,
    StatusCountItem,
)
from app.schemas.common import PaginatedResponse
from app.services.placeholders import (
    AnalyticsService,
    AuditLogService,
    FeedbackService,
    NotificationService,
)
from app.utils.validators import parse_object_id

notifications_router = APIRouter(prefix="/notifications", tags=["Notifications"])
feedback_router = APIRouter(prefix="/feedback", tags=["Feedback"])
analytics_router = APIRouter(prefix="/analytics", tags=["Analytics"])
audit_router = APIRouter(prefix="/audit-logs", tags=["Audit Logs"])

notification_service = NotificationService()
feedback_service = FeedbackService()
analytics_service = AnalyticsService()
audit_service = AuditLogService()


@notifications_router.get(
    "",
    response_model=PaginatedResponse[NotificationResponse],
    summary="List current user's notifications [Placeholder]",
)
def list_notifications(
    is_read: bool | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> PaginatedResponse[NotificationResponse]:
    notification_service.placeholder(f"list:{current_user.id}")
    raise AssertionError("Unreachable")


@notifications_router.patch(
    "/{notification_id}/read",
    response_model=NotificationReadResponse,
    summary="Mark own notification as read [Placeholder]",
)
def mark_notification_read(
    notification_id: str,
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> NotificationReadResponse:
    parse_object_id(notification_id, "notification_id")
    notification_service.placeholder(f"mark_read:{current_user.id}")
    raise AssertionError("Unreachable")


@feedback_router.post(
    "",
    response_model=FeedbackResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit post-resolution feedback (STUDENT reporter only) [Placeholder]",
)
def submit_feedback(
    payload: FeedbackCreateRequest,
    _student: AuthenticatedPrincipal = Depends(require_roles(UserRole.STUDENT)),
) -> FeedbackResponse:
    parse_object_id(payload.issue_id, "issue_id")
    feedback_service.placeholder("submit_feedback")
    raise AssertionError("Unreachable")


@feedback_router.get(
    "/{issue_id}",
    response_model=FeedbackResponse,
    summary="Get feedback for an issue [Placeholder]",
)
def get_feedback(
    issue_id: str,
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> FeedbackResponse:
    parse_object_id(issue_id, "issue_id")
    feedback_service.placeholder(f"get_feedback:{current_user.role.value}")
    raise AssertionError("Unreachable")


@analytics_router.get(
    "/overview",
    response_model=AnalyticsOverviewResponse,
    summary="Get campus maintenance KPI overview (ADMIN only) [Placeholder]",
)
def get_analytics_overview(
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> AnalyticsOverviewResponse:
    analytics_service.placeholder("overview")
    raise AssertionError("Unreachable")


@analytics_router.get(
    "/issues-by-category",
    response_model=list[CategoryCountItem],
    summary="Get issue counts grouped by category (ADMIN only) [Placeholder]",
)
def get_issues_by_category(
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> list[CategoryCountItem]:
    analytics_service.placeholder("issues_by_category")
    raise AssertionError("Unreachable")


@analytics_router.get(
    "/issues-by-status",
    response_model=list[StatusCountItem],
    summary="Get issue counts grouped by status (ADMIN only) [Placeholder]",
)
def get_issues_by_status(
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> list[StatusCountItem]:
    analytics_service.placeholder("issues_by_status")
    raise AssertionError("Unreachable")


@analytics_router.get(
    "/resolution-statistics",
    response_model=ResolutionStatisticsResponse,
    summary="Get resolution timing statistics (ADMIN only) [Placeholder]",
)
def get_resolution_statistics(
    period: str = Query(default="monthly", pattern="^(weekly|monthly)$"),
    months: int = Query(default=6, ge=1, le=24),
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> ResolutionStatisticsResponse:
    analytics_service.placeholder("resolution_statistics")
    raise AssertionError("Unreachable")


@audit_router.get(
    "",
    response_model=PaginatedResponse[AuditLogResponse],
    summary="Query audit log records (ADMIN only) [Placeholder]",
)
def list_audit_logs(
    issue_id: str | None = None,
    actor_id: str | None = None,
    action: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> PaginatedResponse[AuditLogResponse]:
    audit_service.placeholder("list_audit_logs")
    raise AssertionError("Unreachable")
