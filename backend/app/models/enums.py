"""Canonical domain enumerations shared across backend validation and docs."""

from enum import Enum


class UserRole(str, Enum):
    STUDENT = "STUDENT"
    ADMIN = "ADMIN"
    MAINTENANCE_STAFF = "MAINTENANCE_STAFF"


class IssueStatus(str, Enum):
    SUBMITTED = "SUBMITTED"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    ASSIGNED = "ASSIGNED"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"
    REJECTED = "REJECTED"


class IssuePriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class AssignmentStatus(str, Enum):
    ACTIVE = "ACTIVE"
    REASSIGNED = "REASSIGNED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class NotificationType(str, Enum):
    ISSUE_SUBMITTED = "ISSUE_SUBMITTED"
    ISSUE_ASSIGNED = "ISSUE_ASSIGNED"
    STATUS_CHANGED = "STATUS_CHANGED"
    ISSUE_RESOLVED = "ISSUE_RESOLVED"
    FEEDBACK_RECEIVED = "FEEDBACK_RECEIVED"
