"""Assignment schemas."""

from datetime import datetime
from pydantic import BaseModel, Field

from app.models.enums import AssignmentStatus


class AssignmentCreateRequest(BaseModel):
    issue_id: str
    staff_id: str
    notes: str | None = Field(default=None, max_length=1000)


class AssignmentUpdateRequest(BaseModel):
    status: AssignmentStatus | None = None
    notes: str | None = Field(default=None, max_length=1000)


class AssignmentResponse(BaseModel):
    id: str
    issue_id: str
    staff_id: str
    assigned_by: str
    status: AssignmentStatus
    notes: str | None = None
    assigned_at: datetime
    updated_at: datetime
