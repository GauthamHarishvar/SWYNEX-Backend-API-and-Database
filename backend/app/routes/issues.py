from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Query, status
from pymongo.collection import Collection

from app.database import get_issues_collection
from app.models.issue import (
    IssueCategory,
    IssueCreate,
    IssueListResponse,
    IssueResponse,
    IssueStatus,
    IssueUpdate,
)

router = APIRouter(prefix="/issues", tags=["Issues"])


@router.post(
    "",
    response_model=IssueResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new issue",
    description="Create a new campus maintenance issue and store it in MongoDB.",
)
def create_issue(
    payload: IssueCreate,
    collection: Collection = Depends(get_issues_collection),
):
    now = datetime.now(timezone.utc)
    document = {
        "issue_number": f"CF-{now.year}-{uuid4().hex[:6].upper()}",
        "title": payload.title,
        "description": payload.description,
        "category": payload.category.value,
        "location": payload.location,
        "reported_by": payload.reported_by,
        "priority": payload.priority.value,
        "status": IssueStatus.SUBMITTED.value,
        "assigned_to": payload.assigned_to,
        "created_at": now,
        "updated_at": now,
    }
    result = collection.insert_one(document)
    document["_id"] = str(result.inserted_id)
    return IssueResponse(**document)


@router.get(
    "",
    response_model=IssueListResponse,
    summary="List all issues",
    description="Retrieve issues with pagination and optional status or category filters.",
)
def get_issues(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    status_filter: IssueStatus | None = Query(default=None, alias="status"),
    category: IssueCategory | None = None,
    collection: Collection = Depends(get_issues_collection),
):
    query = {}
    if status_filter is not None:
        query["status"] = status_filter.value
    if category is not None:
        query["category"] = category.value

    total = collection.count_documents(query)
    skip = (page - 1) * limit
    cursor = collection.find(query).sort("created_at", -1).skip(skip).limit(limit)

    items = []
    for doc in cursor:
        doc["_id"] = str(doc["_id"])
        items.append(IssueResponse(**doc))

    return IssueListResponse(items=items, total=total, page=page, limit=limit)


@router.get(
    "/{issue_id}",
    response_model=IssueResponse,
    summary="Get an issue by ID",
    description="Retrieve a single campus maintenance issue by its MongoDB ObjectId.",
)
def get_issue_by_id(
    issue_id: str,
    collection: Collection = Depends(get_issues_collection),
):
    if not ObjectId.is_valid(issue_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid issue ID format",
        )

    doc = collection.find_one({"_id": ObjectId(issue_id)})
    if doc is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found",
        )

    doc["_id"] = str(doc["_id"])
    return IssueResponse(**doc)


@router.patch(
    "/{issue_id}",
    response_model=IssueResponse,
    summary="Update an issue",
    description="Update editable fields of an existing campus maintenance issue.",
)
def update_issue(
    issue_id: str,
    payload: IssueUpdate,
    collection: Collection = Depends(get_issues_collection),
):
    if not ObjectId.is_valid(issue_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid issue ID format",
        )

    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided for update",
        )

    for key, value in updates.items():
        if isinstance(value, Enum):
            updates[key] = value.value

    updates["updated_at"] = datetime.now(timezone.utc)

    existing = collection.find_one({"_id": ObjectId(issue_id)})
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found",
        )

    collection.update_one({"_id": ObjectId(issue_id)}, {"$set": updates})
    updated = collection.find_one({"_id": ObjectId(issue_id)})
    updated["_id"] = str(updated["_id"])
    return IssueResponse(**updated)


@router.delete(
    "/{issue_id}",
    summary="Delete an issue",
    description="Delete an issue from MongoDB using its ObjectId.",
)
def delete_issue(
    issue_id: str,
    collection: Collection = Depends(get_issues_collection),
):
    if not ObjectId.is_valid(issue_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid issue ID format",
        )

    result = collection.delete_one({"_id": ObjectId(issue_id)})
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found",
        )

    return {"message": "Issue deleted successfully", "id": issue_id}
