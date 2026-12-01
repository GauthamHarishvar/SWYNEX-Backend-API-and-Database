"""Smoke tests for health check, OpenAPI schema, and error envelope."""

from unittest.mock import patch
from fastapi.testclient import TestClient


def test_health_endpoint_reports_ok(client: TestClient) -> None:
    with patch("app.api.routes.health.mongo_manager.ping", return_value=True):
        response = client.get("/api/v1/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["database"] == "connected"
    assert body["service"] == "CampusFix API"


def test_health_endpoint_handles_unreachable_db(client: TestClient) -> None:
    with patch("app.api.routes.health.mongo_manager.ping", return_value=False):
        response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["database"] == "unreachable"


def test_openapi_schema_exposes_v1_modules(client: TestClient) -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    paths = response.json()["paths"]
    assert "/api/v1/health" in paths
    assert "/api/v1/auth/register" in paths
    assert "/api/v1/auth/login" in paths
    assert "/api/v1/issues" in paths
    assert "/api/v1/assignments" in paths
    assert "/api/v1/analytics/overview" in paths


def test_validation_error_uses_standard_envelope(client: TestClient) -> None:
    response = client.post("/api/v1/auth/register", json={"email": "not-an-email"})
    assert response.status_code == 422
    payload = response.json()
    assert payload["error"]["code"] == "VALIDATION_ERROR"
    assert isinstance(payload["error"]["details"], list)


def test_placeholder_route_returns_501(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "student@campus.edu", "password": "Password123!"},
    )
    assert response.status_code == 501
    assert response.json()["error"]["code"] == "NOT_IMPLEMENTED_IN_STARTER"
