"""Unit and API tests for password hashing, JWT tokens, and RBAC guards."""

from fastapi.testclient import TestClient

from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from app.models.enums import UserRole


def test_password_hashing_roundtrip() -> None:
    plain = "CampusFix!2026"
    hashed = hash_password(plain)
    assert hashed != plain
    assert verify_password(plain, hashed) is True
    assert verify_password("WrongPassword", hashed) is False


def test_jwt_create_and_decode() -> None:
    token = create_access_token(subject="674b1a20c8a1f20012a00001", role=UserRole.STUDENT.value)
    payload = decode_access_token(token)
    assert payload["sub"] == "674b1a20c8a1f20012a00001"
    assert payload["role"] == "STUDENT"
    assert payload["type"] == "access"


def test_protected_endpoint_requires_bearer_token(client: TestClient) -> None:
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "UNAUTHORIZED"


def test_admin_endpoint_blocks_student_role(client: TestClient) -> None:
    student_token = create_access_token(
        subject="674b1a20c8a1f20012a00001",
        role=UserRole.STUDENT.value,
    )
    response = client.get(
        "/api/v1/analytics/overview",
        headers={"Authorization": f"Bearer {student_token}"},
    )
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "FORBIDDEN"


def test_admin_endpoint_allows_admin_past_rbac_to_placeholder(client: TestClient) -> None:
    admin_token = create_access_token(
        subject="674b1a05c8a1f20012a00002",
        role=UserRole.ADMIN.value,
    )
    response = client.get(
        "/api/v1/analytics/overview",
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert response.status_code == 501
    assert response.json()["error"]["code"] == "NOT_IMPLEMENTED_IN_STARTER"
