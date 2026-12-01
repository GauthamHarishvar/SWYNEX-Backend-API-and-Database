from types import SimpleNamespace
from unittest.mock import patch
from bson import ObjectId
from fastapi.testclient import TestClient

from app.database import get_issues_collection
from app.main import app


class FakeCursor:
    def __init__(self, items):
        self.items = list(items)

    def sort(self, field, direction):
        reverse = direction == -1
        self.items.sort(key=lambda item: item.get(field), reverse=reverse)
        return self

    def skip(self, count):
        self.items = self.items[count:]
        return self

    def limit(self, count):
        self.items = self.items[:count]
        return self

    def __iter__(self):
        return iter(self.items)


class FakeCollection:
    def __init__(self):
        self.documents = []

    def insert_one(self, document):
        record = dict(document)
        record["_id"] = ObjectId()
        self.documents.append(record)
        return SimpleNamespace(inserted_id=record["_id"])

    def count_documents(self, query):
        return len(self._filter(query))

    def find(self, query):
        return FakeCursor([dict(doc) for doc in self._filter(query)])

    def find_one(self, query):
        for doc in self._filter(query):
            return dict(doc)
        return None

    def update_one(self, query, update):
        updates = update.get("$set", {})
        matched = 0
        for doc in self.documents:
            if self._matches(doc, query):
                doc.update(updates)
                matched += 1
        return SimpleNamespace(matched_count=matched)

    def delete_one(self, query):
        for index, doc in enumerate(self.documents):
            if self._matches(doc, query):
                self.documents.pop(index)
                return SimpleNamespace(deleted_count=1)
        return SimpleNamespace(deleted_count=0)

    def _filter(self, query):
        return [doc for doc in self.documents if self._matches(doc, query)]

    def _matches(self, doc, query):
        for key, value in query.items():
            if doc.get(key) != value:
                return False
        return True


def make_client():
    fake_collection = FakeCollection()
    app.dependency_overrides[get_issues_collection] = lambda: fake_collection
    return TestClient(app), fake_collection


def sample_issue_payload():
    return {
        "title": "Broken fan in Room 204",
        "description": "The ceiling fan above the front desk is making loud noises and wobbling.",
        "category": "Electrical",
        "location": "Academic Block B - Room 204",
        "reported_by": "student101",
        "priority": "High",
    }


def test_health_endpoint():
    client, _ = make_client()
    with patch("app.main.check_database_connection", return_value=True):
        response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}
    app.dependency_overrides.clear()


def test_create_issue():
    client, _ = make_client()
    response = client.post("/api/v1/issues", json=sample_issue_payload())
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Broken fan in Room 204"
    assert data["category"] == "Electrical"
    assert data["priority"] == "High"
    assert data["status"] == "Submitted"
    assert data["issue_number"].startswith("CF-")
    assert ObjectId.is_valid(data["_id"])
    app.dependency_overrides.clear()


def test_get_all_issues():
    client, _ = make_client()
    client.post("/api/v1/issues", json=sample_issue_payload())
    second_payload = sample_issue_payload()
    second_payload["category"] = "Plumbing"
    second_payload["title"] = "Leaking tap in Hostel B"
    client.post("/api/v1/issues", json=second_payload)

    response = client.get("/api/v1/issues?page=1&limit=10")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 2
    assert len(body["items"]) == 2

    filtered = client.get("/api/v1/issues?category=Plumbing")
    assert filtered.status_code == 200
    assert filtered.json()["total"] == 1
    assert filtered.json()["items"][0]["category"] == "Plumbing"
    app.dependency_overrides.clear()


def test_get_issue_by_id():
    client, _ = make_client()
    created = client.post("/api/v1/issues", json=sample_issue_payload()).json()
    issue_id = created["_id"]

    response = client.get(f"/api/v1/issues/{issue_id}")
    assert response.status_code == 200
    assert response.json()["_id"] == issue_id
    assert response.json()["issue_number"] == created["issue_number"]
    app.dependency_overrides.clear()


def test_update_issue():
    client, _ = make_client()
    created = client.post("/api/v1/issues", json=sample_issue_payload()).json()
    issue_id = created["_id"]

    response = client.patch(
        f"/api/v1/issues/{issue_id}",
        json={"status": "Assigned", "assigned_to": "tech_ravi", "priority": "Critical"},
    )
    assert response.status_code == 200
    updated = response.json()
    assert updated["status"] == "Assigned"
    assert updated["assigned_to"] == "tech_ravi"
    assert updated["priority"] == "Critical"
    assert updated["issue_number"] == created["issue_number"]
    app.dependency_overrides.clear()


def test_update_rejects_auto_generated_fields():
    client, _ = make_client()
    created = client.post("/api/v1/issues", json=sample_issue_payload()).json()
    issue_id = created["_id"]

    response = client.patch(
        f"/api/v1/issues/{issue_id}",
        json={"issue_number": "CF-9999-FAKE"},
    )
    assert response.status_code == 422
    app.dependency_overrides.clear()


def test_delete_issue():
    client, _ = make_client()
    created = client.post("/api/v1/issues", json=sample_issue_payload()).json()
    issue_id = created["_id"]

    delete_response = client.delete(f"/api/v1/issues/{issue_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["id"] == issue_id

    get_response = client.get(f"/api/v1/issues/{issue_id}")
    assert get_response.status_code == 404
    app.dependency_overrides.clear()


def test_invalid_title():
    client, _ = make_client()
    payload = sample_issue_payload()
    payload["title"] = "Fan"
    response = client.post("/api/v1/issues", json=payload)
    assert response.status_code == 422
    app.dependency_overrides.clear()


def test_invalid_category():
    client, _ = make_client()
    payload = sample_issue_payload()
    payload["category"] = "InvalidCategory"
    response = client.post("/api/v1/issues", json=payload)
    assert response.status_code == 422
    app.dependency_overrides.clear()


def test_invalid_priority():
    client, _ = make_client()
    payload = sample_issue_payload()
    payload["priority"] = "Urgent"
    response = client.post("/api/v1/issues", json=payload)
    assert response.status_code == 422
    app.dependency_overrides.clear()


def test_invalid_object_id():
    client, _ = make_client()
    response = client.get("/api/v1/issues/not-a-valid-object-id")
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid issue ID format"
    app.dependency_overrides.clear()
