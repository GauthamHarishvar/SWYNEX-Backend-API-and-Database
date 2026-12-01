"""Validation and formatting helpers for ObjectIds and issue tracking numbers."""

from datetime import datetime, timezone
from bson import ObjectId

from app.core.exceptions import BadRequestException


def parse_object_id(value: str, field_name: str = "id") -> ObjectId:
    """Validate and convert a string into a BSON ObjectId."""
    if not ObjectId.is_valid(value):
        raise BadRequestException(
            message=f"Invalid ObjectId format for '{field_name}'.",
            code="INVALID_OBJECT_ID",
            details={"field": field_name, "value": value},
        )
    return ObjectId(value)


def format_issue_number(sequence: int, year: int | None = None) -> str:
    """Format a deterministic human-readable issue tracking key (e.g., CF-2026-0001)."""
    target_year = year or datetime.now(timezone.utc).year
    return f"CF-{target_year}-{sequence:04d}"
