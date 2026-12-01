"""Unit tests for issue workflow state transitions and validator helpers."""

import pytest

from app.core.exceptions import BadRequestException, ForbiddenException
from app.models.enums import IssueStatus, UserRole
from app.services.issue_service import validate_status_transition
from app.utils.validators import format_issue_number, parse_object_id


def test_valid_issue_lifecycle_transitions() -> None:
    validate_status_transition(IssueStatus.SUBMITTED, IssueStatus.ACKNOWLEDGED, UserRole.ADMIN)
    validate_status_transition(IssueStatus.ACKNOWLEDGED, IssueStatus.ASSIGNED, UserRole.ADMIN)
    validate_status_transition(
        IssueStatus.ASSIGNED, IssueStatus.IN_PROGRESS, UserRole.MAINTENANCE_STAFF
    )
    validate_status_transition(
        IssueStatus.IN_PROGRESS, IssueStatus.RESOLVED, UserRole.MAINTENANCE_STAFF
    )
    validate_status_transition(IssueStatus.RESOLVED, IssueStatus.CLOSED, UserRole.STUDENT)


def test_invalid_skip_transition_raises_bad_request() -> None:
    with pytest.raises(BadRequestException) as exc_info:
        validate_status_transition(IssueStatus.SUBMITTED, IssueStatus.RESOLVED, UserRole.ADMIN)
    assert exc_info.value.code == "INVALID_STATUS_TRANSITION"


def test_unauthorized_role_for_valid_transition_raises_forbidden() -> None:
    with pytest.raises(ForbiddenException):
        validate_status_transition(IssueStatus.SUBMITTED, IssueStatus.ACKNOWLEDGED, UserRole.STUDENT)


def test_object_id_parser_and_issue_number_formatter() -> None:
    oid = parse_object_id("674b1a20c8a1f20012a00001", "user_id")
    assert str(oid) == "674b1a20c8a1f20012a00001"
    assert format_issue_number(42, year=2026) == "CF-2026-0042"

    with pytest.raises(BadRequestException):
        parse_object_id("invalid-id", "user_id")
