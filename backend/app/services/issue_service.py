"""Issue workflow state machine and starter IssueService."""

from app.core.exceptions import (
    BadRequestException,
    ForbiddenException,
    NotImplementedFeatureException,
)
from app.models.enums import IssueStatus, UserRole

# Canonical allowed status transitions mapped to permitted actor roles.
# Matches docs/06-user-workflows.md.
ALLOWED_STATUS_TRANSITIONS: dict[IssueStatus, dict[IssueStatus, set[UserRole]]] = {
    IssueStatus.SUBMITTED: {
        IssueStatus.ACKNOWLEDGED: {UserRole.ADMIN},
        IssueStatus.REJECTED: {UserRole.ADMIN},
    },
    IssueStatus.ACKNOWLEDGED: {
        IssueStatus.ASSIGNED: {UserRole.ADMIN},
        IssueStatus.REJECTED: {UserRole.ADMIN},
    },
    IssueStatus.ASSIGNED: {
        IssueStatus.IN_PROGRESS: {UserRole.MAINTENANCE_STAFF},
        IssueStatus.ASSIGNED: {UserRole.ADMIN},
        IssueStatus.REJECTED: {UserRole.ADMIN},
    },
    IssueStatus.IN_PROGRESS: {
        IssueStatus.RESOLVED: {UserRole.MAINTENANCE_STAFF},
        IssueStatus.ASSIGNED: {UserRole.ADMIN},
    },
    IssueStatus.RESOLVED: {
        IssueStatus.CLOSED: {UserRole.STUDENT, UserRole.ADMIN},
        IssueStatus.IN_PROGRESS: {UserRole.ADMIN},
    },
    IssueStatus.CLOSED: {},
    IssueStatus.REJECTED: {},
}


def validate_status_transition(
    current_status: IssueStatus,
    target_status: IssueStatus,
    actor_role: UserRole,
) -> None:
    """Validate that a workflow transition is structurally legal and permitted for the actor role."""
    possible_targets = ALLOWED_STATUS_TRANSITIONS.get(current_status, {})
    if target_status not in possible_targets:
        raise BadRequestException(
            message=f"Cannot transition issue from {current_status.value} to {target_status.value}.",
            code="INVALID_STATUS_TRANSITION",
            details={
                "current_status": current_status.value,
                "requested_status": target_status.value,
                "allowed_transitions": [s.value for s in possible_targets.keys()],
            },
        )
    allowed_roles = possible_targets[target_status]
    if actor_role not in allowed_roles:
        raise ForbiddenException(
            f"Role '{actor_role.value}' cannot transition an issue from "
            f"{current_status.value} to {target_status.value}."
        )


class IssueService:
    """Starter placeholder for Issue Management business logic (Task 3 implementation)."""

    def placeholder(self, action: str) -> None:
        raise NotImplementedFeatureException(f"IssueService.{action}")
