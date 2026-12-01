"""Issue reporting and management schemas."""

from datetime import datetime
from pydantic import BaseModel, Field

from app.models.enums import IssuePriority, IssueStatus


class AttachmentMeta(BaseModel):
    filename: str = Field(min_length=1, max_length=255)
    url: str = Field(min_length=1, max_length=500)
    content_type: str = Field(pattern=r"^image/(jpeg|png|webp)$")
    size_bytes: int = Field(gt=0, le=5 * 1024 * 1024)
    uploaded_at: datetime | None = None


class IssueCreateRequest(BaseModel):
    title: str = Field(min_length=5, max_length=150)
    description: str = Field(min_length=10, max_length=2000)
    category_id: str
    location_id: str
    attachments: list[AttachmentMeta] = Field(default_factory=list, max_length=5)


class IssueUpdateRequest(BaseModel):
    title: str | None = Field(default=None, min_length=5, max_length=150)
    description: str | None = Field(default=None, min_length=10, max_length=2000)
    priority: IssuePriority | None = None
    status: IssueStatus | None = None
    resolution_notes: str | None = Field(default=None, max_length=2000)
    remarks: str | None = Field(default=None, max_length=500)


class IssueResponse(BaseModel):
    id: str
    issue_number: str
    title: str
    description: str
    category_id: str
    location_id: str
    reported_by: str
    assigned_to: str | None = None
    priority: IssuePriority
    status: IssueStatus
    attachments: list[AttachmentMeta] = Field(default_factory=list)
    resolution_notes: str | None = None
    created_at: datetime
    updated_at: datetime
    resolved_at: datetime | None = None
