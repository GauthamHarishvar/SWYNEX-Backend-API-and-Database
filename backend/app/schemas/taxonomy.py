"""Category and location taxonomy schemas."""

from datetime import datetime
from pydantic import BaseModel, Field


class CategoryCreateRequest(BaseModel):
    name: str = Field(min_length=2, max_length=60)
    description: str | None = Field(default=None, max_length=300)


class CategoryUpdateRequest(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=60)
    description: str | None = Field(default=None, max_length=300)
    is_active: bool | None = None


class CategoryResponse(BaseModel):
    id: str
    name: str
    description: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime


class LocationCreateRequest(BaseModel):
    building: str = Field(min_length=2, max_length=100)
    floor: str = Field(min_length=1, max_length=40)
    room_or_area: str = Field(min_length=1, max_length=100)
    code: str = Field(min_length=2, max_length=32)


class LocationUpdateRequest(BaseModel):
    building: str | None = Field(default=None, min_length=2, max_length=100)
    floor: str | None = Field(default=None, min_length=1, max_length=40)
    room_or_area: str | None = Field(default=None, min_length=1, max_length=100)
    is_active: bool | None = None


class LocationResponse(BaseModel):
    id: str
    building: str
    floor: str
    room_or_area: str
    code: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
