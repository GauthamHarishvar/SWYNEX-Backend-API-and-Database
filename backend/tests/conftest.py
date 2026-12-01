"""Pytest fixtures for testing the CampusFix FastAPI starter."""

from collections.abc import Iterator
import pytest
from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import create_app


@pytest.fixture(autouse=True)
def test_environment(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Provide ephemeral test environment variables without hardcoding secrets in app code."""
    monkeypatch.setenv("JWT_SECRET_KEY", "test-ephemeral-jwt-signing-secret-32chars")
    monkeypatch.setenv("APP_ENV", "test")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


@pytest.fixture()
def client() -> Iterator[TestClient]:
    """Create a FastAPI TestClient instance."""
    app = create_app()
    with TestClient(app) as test_client:
        yield test_client
