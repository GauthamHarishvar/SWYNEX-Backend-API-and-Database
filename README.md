# CampusFix — Smart Campus Issue Reporting and Resolution Platform

> **SWYNEX Technologies Full Stack Development Internship — Task 1: Project Architecture & Starter Repository**

CampusFix is a centralized campus maintenance and issue management platform that enables students to report infrastructure or facility problems across a college campus and allows administrators and maintenance staff to triage, assign, track, and resolve those issues through a structured, auditable workflow.

---

## Problem Statement

Campus maintenance workflows in educational institutions commonly suffer from fragmented reporting and poor visibility:

- **Scattered reporting channels:** Students report broken equipment, plumbing leaks, electrical hazards, or classroom issues via emails, paper slips, or ad-hoc messages.
- **No central administrative oversight:** Facilities administrators lack a single dashboard to monitor incoming requests, prioritize urgent issues, or prevent duplicate work.
- **Unstructured staff dispatch:** Maintenance technicians receive incomplete instructions without clear ownership, location metadata, or supporting photos.
- **Zero status transparency:** Students have no reliable way to track whether a complaint was acknowledged, assigned, or resolved.
- **Missing historical records:** Institutions lack an audit trail of resolution times, recurring campus hotspots, and post-resolution feedback.

---

## Proposed Solution

CampusFix replaces ad-hoc communication with a conventional, role-based full-stack web platform:

1. **Structured Complaint Intake:** Students submit categorized, location-tagged issues with descriptions, image attachments, and an automatically generated human-readable tracking number (e.g., `CF-2026-0001`).
2. **Enforced Status Workflow:** Every issue follows a deterministic lifecycle (`SUBMITTED → ACKNOWLEDGED → ASSIGNED → IN_PROGRESS → RESOLVED → CLOSED`, plus `REJECTED`), with role-restricted transitions.
3. **Role-Based Access Control (RBAC):** Dedicated experiences and API permissions for **Students**, **Administrators**, and **Maintenance Staff**.
4. **In-App Notifications & Audit Trail:** Automated in-app notifications on key events alongside immutable audit logs and assignment records.
5. **Operational Analytics:** Aggregated metrics by status, category, location, and resolution times to guide campus resource allocation.

---

## Key Features

- **Authentication & Authorization:** Registration, login, bcrypt password hashing, JWT bearer authentication, and role-based endpoint guards.
- **Issue Reporting & Media Attachments:** Multi-field complaint submission with category/location selection and validated image upload support.
- **Issue Triage & Staff Assignment:** Filtering, search, priority management (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`), and tracked staff assignments.
- **Workflow State Machine:** Role-validated transitions with transition history recorded in `audit_logs`.
- **In-App Notifications:** Role-targeted alerts stored in MongoDB for new submissions, assignments, and status updates.
- **Analytics Dashboard:** Aggregated KPIs and Recharts visualizations for administrators.
- **Feedback & Resolution Notes:** Technician resolution summaries and student post-resolution ratings/comments.

---

## Technology Stack

| Layer | Technologies |
| --- | --- |
| **Frontend** | React.js, TypeScript, Vite, Tailwind CSS, React Router, Axios, Recharts |
| **Backend** | Python, FastAPI, Pydantic, PyMongo, PyJWT / python-jose, Passlib (bcrypt) |
| **Database** | MongoDB |
| **Tooling & Docs** | Git, GitHub, VS Code, Postman, OpenAPI / Swagger UI |

---

## Architecture Overview

CampusFix follows a **5-layer modular architecture**:

1. **Presentation Layer (React + TypeScript + Vite):** Role-aware SPA with protected routing, AuthContext state management, Axios HTTP client with JWT interceptors, and Tailwind CSS UI.
2. **API Layer (FastAPI):** Versioned REST routes (`/api/v1`), Pydantic request/response validation, JWT dependencies, RBAC enforcement, and centralized exception handling.
3. **Business Logic Layer (Services):** Encapsulates workflow state transitions, assignment orchestration, notification generation, audit logging, and analytics aggregation.
4. **Data Access Layer (Repositories):** PyMongo repository classes isolating MongoDB queries, ObjectId conversion, pagination, and projections.
5. **Database Layer (MongoDB):** Eight document collections (`users`, `issues`, `categories`, `locations`, `assignments`, `notifications`, `feedback`, `audit_logs`) linked via `ObjectId` references and backed by targeted indexes.

See [docs/02-system-architecture.md](docs/02-system-architecture.md) for architecture diagrams and detailed data flows.

---

## Repository Structure

```text
SWYNEX-CampusFix/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/          # Modular FastAPI route handlers (health, auth, users, issues, etc.)
│   │   ├── core/                # Settings, security (JWT/hashing), RBAC dependencies, exceptions
│   │   ├── database/            # MongoDB connection manager & index initialization
│   │   ├── models/              # Domain enums & MongoDB document constants
│   │   ├── schemas/             # Pydantic request/response schemas
│   │   ├── services/            # Business logic layer (starter services & placeholders)
│   │   ├── repositories/        # PyMongo data access repositories
│   │   ├── utils/               # Helpers (ObjectId validation, issue number formatting)
│   │   └── main.py              # FastAPI entry point & router registration
│   ├── tests/                   # Pytest unit & API smoke tests
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/          # Reusable UI & navigation components
│   │   ├── context/             # Authentication context
│   │   ├── hooks/               # Custom hooks (e.g., useAuth)
│   │   ├── layouts/             # Public & Dashboard layouts with responsive sidebar
│   │   ├── pages/
│   │   │   ├── auth/            # Landing, Login, Registration pages
│   │   │   ├── student/         # Student dashboard & placeholder screens
│   │   │   ├── admin/           # Admin dashboard & placeholder screens
│   │   │   └── staff/           # Maintenance staff dashboard & placeholder screens
│   │   ├── routes/              # React Router & ProtectedRoute definitions
│   │   ├── services/            # Axios client & modular API service wrappers
│   │   ├── types/               # TypeScript interfaces matching backend schemas
│   │   ├── utils/               # Formatting & role helpers
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── index.html
│   ├── package.json
│   ├── tailwind.config.js
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── .env.example
├── docs/
│   ├── 01-project-overview.md
│   ├── 02-system-architecture.md
│   ├── 03-database-design.md
│   ├── 04-api-documentation.md
│   ├── 05-frontend-architecture.md
│   ├── 06-user-workflows.md
│   └── 07-security-and-scalability.md
├── .gitignore
├── LICENSE
└── README.md
```

---

## Documentation Index

| Document | Description |
| --- | --- |
| [01-project-overview.md](docs/01-project-overview.md) | Problem context, scope, user roles, and functional/non-functional requirements |
| [02-system-architecture.md](docs/02-system-architecture.md) | 5-layer architecture, Mermaid diagrams, auth/RBAC flow, and error handling |
| [03-database-design.md](docs/03-database-design.md) | MongoDB collection schemas, Extended JSON samples, indexes, and ER diagram |
| [04-api-documentation.md](docs/04-api-documentation.md) | Complete REST API contract, RBAC rules, pagination, and status codes |
| [05-frontend-architecture.md](docs/05-frontend-architecture.md) | Screen inventory, component tree, routing, wireframes, and state design |
| [06-user-workflows.md](docs/06-user-workflows.md) | End-to-end role journeys and status transition state machine |
| [07-security-and-scalability.md](docs/07-security-and-scalability.md) | Security controls, upload validation, auditability, and scaling roadmap |

---

## Installation & Local Setup

### Prerequisites

- **Python** 3.11+
- **Node.js** 18+ and **npm**
- **MongoDB** 6.0+ (local instance or MongoDB Atlas connection string)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd SWYNEX-CampusFix
```

### 2. Backend Setup

```bash
cd backend
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env with your MongoDB URI and a strong JWT_SECRET_KEY

uvicorn app.main:app --reload --port 8000
```

> **Note:** On Windows PowerShell, use `Copy-Item .env.example .env`. Ensure MongoDB is running before calling endpoints that persist or query data.

### 3. Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env
# Verify VITE_API_BASE_URL matches your running backend (default: http://localhost:8000/api/v1)

npm run dev
```

The frontend dev server runs at `http://localhost:5173`.

---

## Environment Variables

### Backend (`backend/.env.example`)

| Variable | Description | Example |
| --- | --- | --- |
| `APP_NAME` | Application display name | `CampusFix API` |
| `APP_ENV` | Environment (`development`, `staging`, `production`) | `development` |
| `API_V1_PREFIX` | Base prefix for v1 routes | `/api/v1` |
| `MONGODB_URI` | MongoDB connection string | `mongodb://localhost:27017` |
| `MONGODB_DB_NAME` | Target MongoDB database name | `campusfix` |
| `JWT_SECRET_KEY` | Cryptographic secret for signing JWTs | `replace-with-secure-random-hex` |
| `JWT_ALGORITHM` | JWT signing algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration lifetime in minutes | `60` |
| `CORS_ORIGINS` | Comma-separated allowed frontend origins | `http://localhost:5173` |
| `MAX_UPLOAD_SIZE_MB` | Maximum attachment file size in MB | `5` |

### Frontend (`frontend/.env.example`)

| Variable | Description | Example |
| --- | --- | --- |
| `VITE_API_BASE_URL` | Base URL for backend REST API | `http://localhost:8000/api/v1` |
| `VITE_APP_NAME` | UI brand title | `CampusFix` |

---

## API Documentation Access

Once the FastAPI backend is running, interactive OpenAPI documentation is automatically exposed at:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`
- **OpenAPI JSON:** `http://localhost:8000/openapi.json`

---

## Starter Status Notice

This repository delivers **Task 1 (Project Architecture & Starter Setup)**:
- Complete architecture, database, API, workflow, and frontend specifications are provided in `docs/`.
- The backend includes a runnable FastAPI skeleton with configuration, health check, centralized exception handling, JWT/password security utilities, Pydantic schemas, and clearly marked placeholder/starter routers, services, and repositories.
- The frontend includes a buildable Vite + React + TypeScript + Tailwind CSS skeleton with routing, Axios client, AuthContext, responsive dashboard layout, and role-based placeholder pages.
- Full business persistence across all CRUD modules is intentionally scoped for subsequent internship implementation tasks.

---

## Development Roadmap

- **Task 1 (Current):** System architecture, MongoDB schema design, REST API contract, frontend wireframes, and starter repository.
- **Task 2:** Authentication, user management, categories, and locations implementation with MongoDB repositories.
- **Task 3:** Issue reporting, image upload handling, staff assignment workflow, and status transition enforcement.
- **Task 4:** In-app notifications, audit log viewer, student feedback, and Recharts analytics integration.
- **Task 5:** End-to-end integration testing, containerization, and deployment readiness.

## Future Enhancements

- Email and push notification delivery channels alongside in-app alerts.
- QR code asset/room tagging to prefill issue locations on mobile browsers.
- SLA breach timers and escalation rules for `CRITICAL` and `HIGH` priority issues.
- Exportable monthly maintenance compliance reports (CSV/PDF).

---

## Contributors

- **[Intern Name]** — Full Stack Development Intern, SWYNEX Technologies *(Placeholder — update with actual contributor details)*
