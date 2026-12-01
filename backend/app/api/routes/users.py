"""User management endpoints (Task 1 starter placeholder routes)."""

from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import AuthenticatedPrincipal, get_current_user, require_roles
from app.models.enums import UserRole
from app.schemas.common import PaginatedResponse
from app.schemas.user import UserCreateByAdminRequest, UserResponse, UserUpdateRequest
from app.services.placeholders import UserService
from app.utils.validators import parse_object_id

router = APIRouter(prefix="/users", tags=["Users"])
user_service = UserService()


@router.get(
    "",
    response_model=PaginatedResponse[UserResponse],
    summary="List all users (ADMIN only) [Placeholder]",
)
def list_users(
    role: UserRole | None = None,
    is_active: bool | None = None,
    search: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> PaginatedResponse[UserResponse]:
    user_service.placeholder("list_users")
    raise AssertionError("Unreachable")


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create staff or admin account (ADMIN only) [Placeholder]",
)
def create_user(
    payload: UserCreateByAdminRequest,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> UserResponse:
    user_service.placeholder("create_user")
    raise AssertionError("Unreachable")


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user profile (ADMIN or Self) [Placeholder]",
)
def get_user(
    user_id: str,
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> UserResponse:
    parse_object_id(user_id, "user_id")
    user_service.placeholder(f"get_user:{current_user.id}")
    raise AssertionError("Unreachable")


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update user profile (ADMIN or scoped Self) [Placeholder]",
)
def update_user(
    user_id: str,
    payload: UserUpdateRequest,
    current_user: AuthenticatedPrincipal = Depends(get_current_user),
) -> UserResponse:
    parse_object_id(user_id, "user_id")
    user_service.placeholder(f"update_user:{current_user.id}")
    raise AssertionError("Unreachable")


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Deactivate or delete user (ADMIN only) [Placeholder]",
)
def delete_user(
    user_id: str,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> None:
    parse_object_id(user_id, "user_id")
    user_service.placeholder("delete_user")
