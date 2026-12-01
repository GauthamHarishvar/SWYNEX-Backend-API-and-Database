"""Maintenance staff assignment endpoints (Task 1 starter placeholder routes)."""

from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import AuthenticatedPrincipal, require_roles
from app.models.enums import AssignmentStatus, UserRole
from app.schemas.assignment import (
    AssignmentCreateRequest,
    AssignmentResponse,
    AssignmentUpdateRequest,
)
from app.schemas.common import PaginatedResponse
from app.services.placeholders import AssignmentService
from app.utils.validators import parse_object_id

router = APIRouter(prefix="/assignments", tags=["Assignments"])
assignment_service = AssignmentService()


@router.post(
    "",
    response_model=AssignmentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Assign issue to maintenance staff (ADMIN only) [Placeholder]",
)
def create_assignment(
    payload: AssignmentCreateRequest,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> AssignmentResponse:
    parse_object_id(payload.issue_id, "issue_id")
    parse_object_id(payload.staff_id, "staff_id")
    assignment_service.placeholder("create_assignment")
    raise AssertionError("Unreachable")


@router.get(
    "",
    response_model=PaginatedResponse[AssignmentResponse],
    summary="List assignments (ADMIN all; MAINTENANCE_STAFF own) [Placeholder]",
)
def list_assignments(
    issue_id: str | None = None,
    staff_id: str | None = None,
    status_filter: AssignmentStatus | None = Query(default=None, alias="status"),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    current_user: AuthenticatedPrincipal = Depends(
        require_roles(UserRole.ADMIN, UserRole.MAINTENANCE_STAFF)
    ),
) -> PaginatedResponse[AssignmentResponse]:
    assignment_service.placeholder(f"list_assignments:{current_user.role.value}")
    raise AssertionError("Unreachable")


@router.patch(
    "/{assignment_id}",
    response_model=AssignmentResponse,
    summary="Update assignment status/notes (ADMIN or assigned staff) [Placeholder]",
)
def update_assignment(
    assignment_id: str,
    payload: AssignmentUpdateRequest,
    current_user: AuthenticatedPrincipal = Depends(
        require_roles(UserRole.ADMIN, UserRole.MAINTENANCE_STAFF)
    ),
) -> AssignmentResponse:
    parse_object_id(assignment_id, "assignment_id")
    assignment_service.placeholder(f"update_assignment:{current_user.role.value}")
    raise AssertionError("Unreachable")
