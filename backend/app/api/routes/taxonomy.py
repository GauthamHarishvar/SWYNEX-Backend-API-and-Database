"""Category and location management endpoints (Task 1 starter placeholder routes)."""

from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import AuthenticatedPrincipal, get_current_user, require_roles
from app.models.enums import UserRole
from app.schemas.common import PaginatedResponse
from app.schemas.taxonomy import (
    CategoryCreateRequest,
    CategoryResponse,
    CategoryUpdateRequest,
    LocationCreateRequest,
    LocationResponse,
    LocationUpdateRequest,
)
from app.services.placeholders import TaxonomyService
from app.utils.validators import parse_object_id

categories_router = APIRouter(prefix="/categories", tags=["Categories"])
locations_router = APIRouter(prefix="/locations", tags=["Locations"])
taxonomy_service = TaxonomyService()


@categories_router.get(
    "",
    response_model=PaginatedResponse[CategoryResponse],
    summary="List issue categories [Placeholder]",
)
def list_categories(
    is_active: bool | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    _user: AuthenticatedPrincipal = Depends(get_current_user),
) -> PaginatedResponse[CategoryResponse]:
    taxonomy_service.placeholder("list_categories")
    raise AssertionError("Unreachable")


@categories_router.post(
    "",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create issue category (ADMIN only) [Placeholder]",
)
def create_category(
    payload: CategoryCreateRequest,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> CategoryResponse:
    taxonomy_service.placeholder("create_category")
    raise AssertionError("Unreachable")


@categories_router.patch(
    "/{category_id}",
    response_model=CategoryResponse,
    summary="Update issue category (ADMIN only) [Placeholder]",
)
def update_category(
    category_id: str,
    payload: CategoryUpdateRequest,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> CategoryResponse:
    parse_object_id(category_id, "category_id")
    taxonomy_service.placeholder("update_category")
    raise AssertionError("Unreachable")


@locations_router.get(
    "",
    response_model=PaginatedResponse[LocationResponse],
    summary="List campus locations [Placeholder]",
)
def list_locations(
    building: str | None = None,
    is_active: bool | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    _user: AuthenticatedPrincipal = Depends(get_current_user),
) -> PaginatedResponse[LocationResponse]:
    taxonomy_service.placeholder("list_locations")
    raise AssertionError("Unreachable")


@locations_router.post(
    "",
    response_model=LocationResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create campus location (ADMIN only) [Placeholder]",
)
def create_location(
    payload: LocationCreateRequest,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> LocationResponse:
    taxonomy_service.placeholder("create_location")
    raise AssertionError("Unreachable")


@locations_router.patch(
    "/{location_id}",
    response_model=LocationResponse,
    summary="Update campus location (ADMIN only) [Placeholder]",
)
def update_location(
    location_id: str,
    payload: LocationUpdateRequest,
    _admin: AuthenticatedPrincipal = Depends(require_roles(UserRole.ADMIN)),
) -> LocationResponse:
    parse_object_id(location_id, "location_id")
    taxonomy_service.placeholder("update_location")
    raise AssertionError("Unreachable")
