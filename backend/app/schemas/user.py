"""User management schemas."""

from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

from app.models.enums import UserRole


class UserCreateByAdminRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: UserRole
    department: str | None = Field(default=None, max_length=100)


class UserUpdateRequest(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    department: str | None = Field(default=None, max_length=100)
    role: UserRole | None = None
    is_active: bool | None = None


class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: UserRole
    department: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
