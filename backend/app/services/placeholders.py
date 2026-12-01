"""Placeholder service classes for Task 1 starter architecture.

Each service defines the clean application boundary documented in docs/02-system-architecture.md
and explicitly raises NotImplementedFeatureException until wired in Tasks 2-4.
"""

from app.core.exceptions import NotImplementedFeatureException


class AuthService:
    """Placeholder for authentication & registration workflows (Task 2)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"AuthService.{action}")


class UserService:
    """Placeholder for user management workflows (Task 2)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"UserService.{action}")


class AssignmentService:
    """Placeholder for maintenance staff dispatch workflows (Task 3)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"AssignmentService.{action}")


class TaxonomyService:
    """Placeholder for categories and locations management (Task 2)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"TaxonomyService.{action}")


class NotificationService:
    """Placeholder for in-app notification workflows (Task 4)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"NotificationService.{action}")


class FeedbackService:
    """Placeholder for student post-resolution feedback workflows (Task 4)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"FeedbackService.{action}")


class AnalyticsService:
    """Placeholder for MongoDB aggregation analytics (Task 4)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"AnalyticsService.{action}")


class AuditLogService:
    """Placeholder for immutable audit log queries (Task 4)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"AuditLogService.{action}")
