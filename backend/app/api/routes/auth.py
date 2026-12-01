"""Authentication endpoints (Task 1 starter placeholder routes)."""

from fastapi import APIRouter, Depends, status

from app.core.dependencies import AuthenticatedPrincipal, get_current_user
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserSummary
from app.services.placeholders import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])
auth_service = AuthService()


@router.post(
    "/register",
    response_model=UserSummary,
    status_code=status.HTTP_201_CREATED,
    summary="Register a student account [Placeholder]",
)
def register_student(payload: RegisterRequest) -> UserSummary:
    """Public registration endpoint (assigns STUDENT role; Task 2 persistence placeholder)."""
    auth_service.placeholder("register")
    raise AssertionError("Unreachable")


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Authenticate and issue JWT access token [Placeholder]",
)
def login(payload: LoginRequest) -> TokenResponse:
    """Credential verification and JWT issuance (Task 2 persistence placeholder)."""
    auth_service.placeholder("login")
    raise AssertionError("Unreachable")


@router.get(
    "/me",
    response_model=UserSummary,
    summary="Get authenticated user profile [Placeholder]",
)
def get_me(current_user: AuthenticatedPrincipal = Depends(get_current_user)) -> UserSummary:
    """Return current user profile (JWT validated; DB profile lookup placeholder)."""
    auth_service.placeholder(f"get_me:{current_user.id}")
    raise AssertionError("Unreachable")
