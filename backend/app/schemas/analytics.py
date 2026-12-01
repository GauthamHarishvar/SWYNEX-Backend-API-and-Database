"""Notification, feedback, analytics, and audit log schemas."""

from datetime import datetime
from typing import Any
from pydantic import BaseModel, Field

from app.models.enums import IssuePriority, IssueStatus, NotificationType, UserRole


class NotificationResponse(BaseModel):
    id: str
    recipient_id: str
    issue_id: str | None = None
    type: NotificationType
    title: str
    message: str
    is_read: bool
    created_at: datetime
    read_at: datetime | None = None


class NotificationReadResponse(BaseModel):
    id: str
    is_read: bool
    read_at: datetime


class FeedbackCreateRequest(BaseModel):
    issue_id: str
    rating: int = Field(ge=1, le=5)
    comment: str | None = Field(default=None, max_length=1000)


class FeedbackResponse(BaseModel):
    id: str
    issue_id: str
    student_id: str
    rating: int
    comment: str | None = None
    created_at: datetime


class AnalyticsOverviewResponse(BaseModel):
    total_issues: int
    pending_issues: int
    in_progress_issues: int
    resolved_issues: int
    rejected_issues: int
    average_feedback_rating: float | None = None


class CategoryCountItem(BaseModel):
    category_id: str
    category_name: str
    count: int


class StatusCountItem(BaseModel):
    status: IssueStatus
    count: int


class PriorityResolutionItem(BaseModel):
    priority: IssuePriority
    average_hours: float
    count: int


class ResolutionStatisticsResponse(BaseModel):
    average_resolution_hours: float
    median_resolution_hours: float
    resolved_last_30_days: int
    by_priority: list[PriorityResolutionItem]


class AuditLogResponse(BaseModel):
    id: str
    actor_id: str
    actor_role: UserRole
    action: str
    entity_type: str
    entity_id: str
    issue_id: str | None = None
    previous_state: dict[str, Any] | None = None
    new_state: dict[str, Any] | None = None
    remarks: str | None = None
    created_at: datetime
