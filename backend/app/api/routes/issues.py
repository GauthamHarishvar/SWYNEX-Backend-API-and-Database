"""Issue reporting and management endpoints (Task 1 starter placeholder routes)."""

from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import AuthenticatedPrincipal, get_current_user, require_roles
from app.models.enums import IssuePriority, IssueStatus, UserRole
from app.schemas.common import PaginatedResponse
from app.schemas.issue import IssueCreateRequest, IssueResponse, IssueUpdateRequest
from app.services.issue_service import IssueService
from app.utils.validators import parse_object_id

router = APIRouter(prefix="/issues", tags=["Issues"])
issue_service = IssueService()


@router.post(
    "",
    response_model=IssueResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a new campus issue (STUDENT only) [Placeholder]",
)
def create_issue(
    payload: IssueCreateRequest,
    _student: AuthenticatedPrincipal = Depends(require_roles(UserRole.STUDENT)),
) -> IssueResponse:
    parse_object_id(payload.category_id, "category_id")
    parse_object_id(payload.location_id, "location_id")
    issue_service.placeholder("create_issue")
    raise AssertionError("Unreachable")


@router.get(
    "",
    response_model=PaginatedResponse[IssueResponse],
    summary="List issues scoped by caller role [Placeholder]",
)
def list_issues(
    status_filter: IssueStatus | None = Query(default=None, alias="status"),
    priority: IssuePriority | None = None,
    category_id: str | None = None,
    location_id: str | None = None,
    assigned_to: str | None = None,
    search: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> PaginatedResponse[IssueResponse]:
    issue_service.placeholder(f"list_issues:{current_user.role.value}")
    raise AssertionError("Unreachable")


@router.get(
    "/{issue_id}",
    response_model=IssueResponse,
    summary="Get issue details (role & ownership scoped) [Placeholder]",
)
def get_issue(
    issue_id: str,
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> IssueResponse:
    parse_object_id(issue_id, "issue_id")
    issue_service.placeholder(f"get_issue:{current_user.role.value}")
    raise AssertionError("Unreachable")


@router.patch(
    "/{issue_id}",
    response_model=IssueResponse,
    summary="Update issue fields or transition workflow status [Placeholder]",
)
def update_issue(
    issue_id: str,
    payload: IssueUpdateRequest,
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> IssueResponse:
    parse_object_id(issue_id, "issue_id")
    issue_service.placeholder(f"update_issue:{current_user.role.value}")
    raise AssertionError("Unreachable")


@router.delete(
    "/{issue_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an issue (ADMIN only) [Placeholder]",
)
def delete_issue(
    issue_id: str,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> None:
    parse_object_id(issue_id, "issue_id")
    issue_service.placeholder("delete_issue")
