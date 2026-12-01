"""Domain repository skeletons for Task 1 starter architecture.

Note: These classes establish the PyMongo repository layer boundaries.
Full query methods are implemented in subsequent internship tasks.
"""

from typing import Any
from pymongo.database import Database

from app.models.collections import Collections
from app.repositories.base import BaseRepository, serialize_document


class UserRepository(BaseRepository):
    """Data access for the `users` collection."""

    DEFAULT_PROJECTION = {"password_hash": 0}

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.USERS)

    def find_by_email(self, email: str, include_password: bool = False) -> dict[str, Any] | None:
        projection = None if include_password else self.DEFAULT_PROJECTION
        doc = self.collection.find_one({"email": email.lower()}, projection)
        return serialize_document(doc)


class IssueRepository(BaseRepository):
    """Data access for the `issues` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.ISSUES)


class CategoryRepository(BaseRepository):
    """Data access for the `categories` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.CATEGORIES)


class LocationRepository(BaseRepository):
    """Data access for the `locations` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.LOCATIONS)


class AssignmentRepository(BaseRepository):
    """Data access for the `assignments` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.ASSIGNMENTS)


class NotificationRepository(BaseRepository):
    """Data access for the `notifications` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.NOTIFICATIONS)


class FeedbackRepository(BaseRepository):
    """Data access for the `feedback` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.FEEDBACK)


class AuditLogRepository(BaseRepository):
    """Data access for the `audit_logs` collection."""

    def __init__(self, db: Database) -> None:
        super().__init__(db, Collections.AUDIT_LOGS)
