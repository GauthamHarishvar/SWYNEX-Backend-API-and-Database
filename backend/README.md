# CampusFix Backend API

CampusFix is a smart campus issue reporting and resolution platform built for the SWYNEX Technologies Full Stack Development Internship (Task 2: Backend API and Database).

## Technology Stack

- **Python**
- **FastAPI**
- **MongoDB** (local or MongoDB Atlas)
- **PyMongo**
- **Pydantic**
- **Uvicorn**
- **Pytest** & **HTTPX**

## Folder Structure

```text
backend/
├── app/
│   ├── main.py            # FastAPI application entry point and health endpoint
│   ├── database.py        # PyMongo client and database connection helpers
│   ├── models/
│   │   └── issue.py       # Pydantic models and validation rules
│   └── routes/
│       └── issues.py      # Issue CRUD API endpoints
├── tests/
│   └── test_issues.py     # Pytest API & validation tests (mocked DB)
├── .env.example
├── requirements.txt
└── README.md
```

## MongoDB Configuration

Create a `.env` file in `backend/` based on `.env.example`:

```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=campusfix
```

For MongoDB Atlas, replace `MONGODB_URI` with your `mongodb+srv://...` connection string (never commit `.env` to Git).

## Installation & Running Locally

```bash
cd backend
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/api/v1/health` | Check API and MongoDB connection status |
| `POST` | `/api/v1/issues` | Create a new campus issue |
| `GET` | `/api/v1/issues` | List issues with pagination and optional `status` / `category` filters |
| `GET` | `/api/v1/issues/{issue_id}` | Get a single issue by MongoDB ObjectId |
| `PATCH` | `/api/v1/issues/{issue_id}` | Update allowed issue fields |
| `DELETE` | `/api/v1/issues/{issue_id}` | Delete an issue by ObjectId |

## Swagger Documentation

With the server running, open:

- **Swagger UI:** http://127.0.0.1:8000/docs

## Running Tests

```bash
pytest -v
```
