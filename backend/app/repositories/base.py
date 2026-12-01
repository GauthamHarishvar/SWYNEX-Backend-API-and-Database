"""Base PyMongo repository providing common CRUD and pagination helpers."""

from math import ceil
from typing import Any

from bson import ObjectId
from pymongo.collection import Collection
from pymongo.database import Database


def serialize_document(doc: dict[str, Any] | None) -> dict[str, Any] | None:
    """Convert a MongoDB document's ObjectId fields to strings for API serialization."""
    if doc is None:
        return None
    serialized: dict[str, Any] = {}
    for key, value in doc.items():
        if key == "_id":
            serialized["id"] = str(value)
        elif isinstance(value, ObjectId):
            serialized[key] = str(value)
        else:
            serialized[key] = value
    return serialized


class BaseRepository:
    """Shared data-access operations for a single MongoDB collection."""

    def __init__(self, db: Database, collection_name: str) -> None:
        self.collection: Collection = db[collection_name]

    def find_by_id(
        self,
        object_id: ObjectId,
        projection: dict[str, int] | None = None,
    ) -> dict[str, Any] | None:
        doc = self.collection.find_one({"_id": object_id}, projection)
        return serialize_document(doc)

    def find_paginated(
        self,
        filter_query: dict[str, Any],
        page: int = 1,
        limit: int = 20,
        sort: list[tuple[str, int]] | None = None,
        projection: dict[str, int] | None = None,
    ) -> dict[str, Any]:
        total = self.collection.count_documents(filter_query)
        skip = (page - 1) * limit
        cursor = self.collection.find(filter_query, projection)
        if sort:
            cursor = cursor.sort(sort)
        items = [serialize_document(doc) for doc in cursor.skip(skip).limit(limit)]
        return {
            "items": items,
            "pagination": {
                "page": page,
                "limit": limit,
                "total": total,
                "total_pages": ceil(total / limit) if total > 0 else 0,
            },
        }

    def insert_one(self, document: dict[str, Any]) -> dict[str, Any]:
        result = self.collection.insert_one(document)
        created = self.collection.find_one({"_id": result.inserted_id})
        assert created is not None
        return serialize_document(created)  # type: ignore[return-value]
