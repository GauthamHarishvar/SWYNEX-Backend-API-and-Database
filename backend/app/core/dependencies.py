"""FastAPI dependencies for authentication and role-based access control (RBAC)."""

from dataclasses import dataclass
from typing import Callable

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.core.security import decode_access_token
from app.models.enums import UserRole

bearer_scheme = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class AuthenticatedPrincipal:
    """Authenticated user identity extracted from a validated JWT token."""

    id: str
    role: UserRole


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> AuthenticatedPrincipal:
    """Validate Bearer JWT and return the authenticated principal.

    Note: In the full implementation (Task 2), this dependency will also verify
    that the user exists and has `is_active=True` in the MongoDB `users` collection.
    """
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise UnauthorizedException("Bearer authentication token is missing.")

    payload = decode_access_token(credentials.credentials)
    try:
        role = UserRole(payload["role"])
    except ValueError as exc:
        raise UnauthorizedException("Token contains an unrecognized user role.") from exc

    return AuthenticatedPrincipal(id=str(payload["sub"]), role=role)


def require_roles(*allowed_roles: UserRole) -> Callable[[AuthenticatedPrincipal], AuthenticatedPrincipal]:
    """Dependency factory enforcing that the authenticated user holds an allowed role."""

    def _role_guard(
        current_user: AuthenticatedPrincipal = Depends(get_current_user),
    ) -> AuthenticatedPrincipal:
        if current_user.role not in allowed_roles:
            raise ForbiddenException(
                f"Role '{current_user.role.value}' is not authorized for this resource."
            )
        return current_user

    return _role_guard
