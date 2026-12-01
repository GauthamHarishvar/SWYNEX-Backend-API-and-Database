"""MongoDB index declarations matching docs/03-database-design.md."""

from pymongo import ASCENDING, DESCENDING, TEXT
from pymongo.database import Database

from app.models.collections import Collections


def ensure_indexes(db: Database) -> None:
    """Create indexes idempotently across all 8 CampusFix collections."""
    # users
    db[Collections.USERS].create_index([("email", ASCENDING)], unique=True, name="idx_users_email_unique")
    db[Collections.USERS].create_index(
        [("role", ASCENDING), ("is_active", ASCENDING)],
        name="idx_users_role_active",
    )

    # issues
    db[Collections.ISSUES].create_index(
        [("issue_number", ASCENDING)], unique=True, name="idx_issues_number_unique"
    )
    db[Collections.ISSUES].create_index(
        [("reported_by", ASCENDING), ("created_at", DESCENDING)],
        name="idx_issues_reporter_created",
    )
    db[Collections.ISSUES].create_index(
        [("assigned_to", ASCENDING), ("status", ASCENDING)],
        name="idx_issues_staff_status",
    )
    db[Collections.ISSUES].create_index(
        [("status", ASCENDING), ("priority", ASCENDING), ("created_at", DESCENDING)],
        name="idx_issues_status_priority_created",
    )
    db[Collections.ISSUES].create_index(
        [("category_id", ASCENDING), ("location_id", ASCENDING)],
        name="idx_issues_category_location",
    )
    db[Collections.ISSUES].create_index(
        [("title", TEXT), ("description", TEXT)],
        name="idx_issues_text_search",
    )

    # categories
    db[Collections.CATEGORIES].create_index(
        [("name", ASCENDING)], unique=True, name="idx_categories_name_unique"
    )
    db[Collections.CATEGORIES].create_index([("is_active", ASCENDING)], name="idx_categories_active")

    # locations
    db[Collections.LOCATIONS].create_index(
        [("code", ASCENDING)], unique=True, name="idx_locations_code_unique"
    )
    db[Collections.LOCATIONS].create_index(
        [("building", ASCENDING), ("floor", ASCENDING)],
        name="idx_locations_building_floor",
    )

    # assignments
    db[Collections.ASSIGNMENTS].create_index(
        [("issue_id", ASCENDING), ("assigned_at", DESCENDING)],
        name="idx_assignments_issue_date",
    )
    db[Collections.ASSIGNMENTS].create_index(
        [("staff_id", ASCENDING), ("status", ASCENDING)],
        name="idx_assignments_staff_status",
    )

    # notifications
    db[Collections.NOTIFICATIONS].create_index(
        [("recipient_id", ASCENDING), ("is_read", ASCENDING), ("created_at", DESCENDING)],
        name="idx_notifications_recipient_read_created",
    )

    # feedback
    db[Collections.FEEDBACK].create_index(
        [("issue_id", ASCENDING)], unique=True, name="idx_feedback_issue_unique"
    )
    db[Collections.FEEDBACK].create_index(
        [("student_id", ASCENDING), ("created_at", DESCENDING)],
        name="idx_feedback_student_created",
    )

    # audit_logs
    db[Collections.AUDIT_LOGS].create_index(
        [("issue_id", ASCENDING), ("created_at", DESCENDING)],
        name="idx_audit_issue_created",
    )
    db[Collections.AUDIT_LOGS].create_index(
        [("actor_id", ASCENDING), ("created_at", DESCENDING)],
        name="idx_audit_actor_created",
    )
    db[Collections.AUDIT_LOGS].create_index(
        [("action", ASCENDING), ("created_at", DESCENDING)],
        name="idx_audit_action_created",
    )
