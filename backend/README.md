# CampusFix Backend (FastAPI + PyMongo)

Starter backend service for **CampusFix — Smart Campus Issue Reporting and Resolution Platform**.

## Architecture Layout

- `app/main.py`: FastAPI entry point, CORS setup, lifespan hooks, exception handlers, and `/api/v1` router registration.
- `app/core/`: Environment configuration (`config.py`), JWT & password security (`security.py`), RBAC dependencies (`dependencies.py`), and centralized exception definitions (`exceptions.py`).
- `app/database/`: PyMongo client lifecycle (`mongodb.py`) and collection index definitions (`indexes.py`).
- `app/models/`: Domain enums (`UserRole`, `IssueStatus`, `IssuePriority`, `AssignmentStatus`, `NotificationType`) and collection name constants.
- `app/schemas/`: Pydantic request/response contracts matching [docs/04-api-documentation.md](../docs/04-api-documentation.md).
- `app/repositories/`: PyMongo repository base class and domain repository skeletons.
- `app/services/`: Business logic service layer (contains workflow transition rules and clearly marked Task 1 placeholder methods).
- `app/api/routes/`: Versioned REST route modules exposed in OpenAPI / Swagger UI.
- `tests/`: Pytest unit and FastAPI `TestClient` smoke tests.

## Implementation Status (Task 1)

- **Implemented in Starter:** Settings loader, MongoDB connection helper, `/api/v1/health` endpoint, password hashing & JWT utilities, RBAC dependency guards, centralized error handler, workflow transition validator, OpenAPI schemas, and unit/smoke tests.
- **Placeholders for Subsequent Tasks:** Domain CRUD persistence in `auth`, `users`, `issues`, `assignments`, `categories`, `locations`, `notifications`, `feedback`, `analytics`, and `audit_logs` currently return `501 Not Implemented` or raise `NotImplementedFeatureError` where MongoDB persistence is not yet wired.

## Local Setup

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Interactive API docs will be available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Running Tests

```bash
pytest -v
```
