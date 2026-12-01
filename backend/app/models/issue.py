from datetime import datetime
from enum import Enum
from pydantic import BaseModel, ConfigDict, Field, field_validator


class IssueCategory(str, Enum):
    ELECTRICAL = "Electrical"
    PLUMBING = "Plumbing"
    INFRASTRUCTURE = "Infrastructure"
    LABORATORY_EQUIPMENT = "Laboratory Equipment"
    CLASSROOM_EQUIPMENT = "Classroom Equipment"
    HOSTEL = "Hostel"
    CLEANING = "Cleaning"
    OTHER = "Other"


class IssuePriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class IssueStatus(str, Enum):
    SUBMITTED = "Submitted"
    ACKNOWLEDGED = "Acknowledged"
    ASSIGNED = "Assigned"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"
    REJECTED = "Rejected"


class IssueCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=5, max_length=120)
    description: str = Field(min_length=10, max_length=2000)
    category: IssueCategory
    location: str = Field(min_length=1, max_length=200)
    reported_by: str = Field(min_length=1, max_length=120)
    priority: IssuePriority = IssuePriority.MEDIUM
    assigned_to: str | None = Field(default=None, max_length=120)

    @field_validator("title", "description", "location", "reported_by")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be empty")
        return cleaned

    @field_validator("title")
    @classmethod
    def validate_title_length(cls, value: str) -> str:
        if len(value) < 5 or len(value) > 120:
            raise ValueError("Title must be between 5 and 120 characters")
        return value

    @field_validator("description")
    @classmethod
    def validate_description_length(cls, value: str) -> str:
        if len(value) < 10 or len(value) > 2000:
            raise ValueError("Description must be between 10 and 2000 characters")
        return value


class IssueUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, min_length=5, max_length=120)
    description: str | None = Field(default=None, min_length=10, max_length=2000)
    category: IssueCategory | None = None
    location: str | None = Field(default=None, min_length=1, max_length=200)
    priority: IssuePriority | None = None
    status: IssueStatus | None = None
    assigned_to: str | None = Field(default=None, max_length=120)

    @field_validator("title", "description", "location", "assigned_to")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be empty")
        return cleaned

    @field_validator("title")
    @classmethod
    def validate_optional_title(cls, value: str | None) -> str | None:
        if value is not None and (len(value) < 5 or len(value) > 120):
            raise ValueError("Title must be between 5 and 120 characters")
        return value

    @field_validator("description")
    @classmethod
    def validate_optional_description(cls, value: str | None) -> str | None:
        if value is not None and (len(value) < 10 or len(value) > 2000):
            raise ValueError("Description must be between 10 and 2000 characters")
        return value


class IssueResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str = Field(alias="_id")
    issue_number: str
    title: str
    description: str
    category: IssueCategory
    location: str
    reported_by: str
    priority: IssuePriority
    status: IssueStatus
    assigned_to: str | None = None
    created_at: datetime
    updated_at: datetime


class IssueListResponse(BaseModel):
    items: list[IssueResponse]
    total: int
    page: int
    limit: int
