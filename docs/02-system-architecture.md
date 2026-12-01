# 02 — System Architecture

## 1. Architectural Style

CampusFix uses a **modular 5-layer client–server architecture** separating the React Single-Page Application (SPA) from a stateless FastAPI REST backend backed by MongoDB. Each layer has explicit responsibilities and communicates strictly with adjacent layers through typed contracts (TypeScript interfaces on the frontend, Pydantic schemas and Python domain models on the backend).

---

## 2. Layered System Architecture

```mermaid
flowchart TB
    subgraph Presentation["1. Presentation Layer (React + TypeScript + Vite)"]
        UI["Pages & Reusable Components\n(Public, Student, Admin, Staff)"]
        Router["React Router\n(ProtectedRoute & Role Guards)"]
        AuthCtx["AuthContext\n(JWT & Current User State)"]
        Axios["Axios API Client\n(Interceptors & Module Services)"]
        UI --> Router
        UI --> AuthCtx
        UI --> Axios
        AuthCtx --> Axios
    end

    subgraph API["2. API Layer (FastAPI)"]
        Main["FastAPI App & CORS Middleware"]
        ExHandler["Centralized Exception Handlers"]
        AuthDep["Auth & RBAC Dependencies\n(get_current_user, require_roles)"]
        Routers["Versioned REST Routers (/api/v1/*)\n+ Pydantic Request/Response Validation"]
        Main --> ExHandler
        Main --> Routers
        Routers --> AuthDep
    end

    subgraph Logic["3. Business Logic Layer (Services)"]
        AuthSvc["AuthService & UserService"]
        IssueSvc["IssueService\n(Workflow State Machine)"]
        AssignSvc["AssignmentService"]
        NotifSvc["NotificationService"]
        AnalyticsSvc["AnalyticsService"]
        FeedbackSvc["FeedbackService"]
        AuditSvc["AuditLogService"]
        IssueSvc --> NotifSvc
        IssueSvc --> AuditSvc
        AssignSvc --> NotifSvc
        AssignSvc --> AuditSvc
    end

    subgraph DataAccess["4. Data Access Layer (Repositories)"]
        BaseRepo["BaseRepository (PyMongo CRUD, Pagination)"]
        Repos["Domain Repositories\n(User, Issue, Category, Location,\nAssignment, Notification, Feedback, AuditLog)"]
        BaseRepo --> Repos
    end

    subgraph DB["5. Database Layer (MongoDB)"]
        Mongo[("MongoDB Database: campusfix\n8 Indexed Collections\nLinked via ObjectId References")]
    end

    Axios -- "HTTPS / JSON + Bearer JWT" --> Main
    Routers --> Logic
    Logic --> DataAccess
    Repos -- "PyMongo Driver" --> Mongo
```

---

## 3. Layer Responsibilities

### Layer 1: Presentation Layer (Frontend)
- **Framework:** React.js with TypeScript, bundled via Vite and styled with Tailwind CSS.
- **Responsibilities:**
  - Render role-appropriate dashboards, forms, tables, and Recharts analytics visualizations.
  - Enforce client-side route protection (`ProtectedRoute`) based on authenticated user role (`STUDENT`, `ADMIN`, `MAINTENANCE_STAFF`).
  - Maintain authentication session state (`AuthContext`) and persist JWT tokens safely for API calls.
  - Centralize HTTP calls in `src/services/` with an Axios instance that attaches `Authorization: Bearer <token>` and handles `401 Unauthorized` redirects.
  - Client-side validation for immediate UX feedback (never relied upon as a security boundary).

### Layer 2: API Layer (FastAPI)
- **Framework:** FastAPI with Pydantic v2.
- **Responsibilities:**
  - Expose REST endpoints under `/api/v1`.
  - Automatically validate request payloads, path parameters, and query parameters via Pydantic schemas.
  - Enforce authentication (`get_current_user`) and RBAC (`require_roles(...)`) through FastAPI `Depends()`.
  - Translate domain and database exceptions into uniform JSON error responses via centralized exception handlers.
  - Generate live OpenAPI 3.1 specifications at `/openapi.json`, `/docs` (Swagger UI), and `/redoc`.

### Layer 3: Business Logic Layer (Services)
- **Responsibilities:**
  - **`AuthService`:** Password verification, bcrypt hashing, registration role enforcement (`STUDENT` only on public signup), and JWT token generation.
  - **`IssueService`:** Generate sequential `issue_number` values, validate category/location existence, enforce the issue status state machine, and restrict field mutations by role.
  - **`AssignmentService`:** Verify target user holds `MAINTENANCE_STAFF` role, create/update `assignments` records, synchronize `issues.assigned_to` and `issues.status = ASSIGNED`.
  - **`NotificationService`:** Create targeted in-app notifications when issues are submitted, assigned, or updated.
  - **`AnalyticsService`:** Execute MongoDB aggregation pipelines for overview KPIs, category breakdowns, status distributions, and resolution duration statistics.
  - **`FeedbackService`:** Ensure feedback is submitted only once per `RESOLVED` or `CLOSED` issue by its original reporter.
  - **`AuditLogService`:** Record immutable audit entries for status transitions, priority updates, assignments, and user management events.

### Layer 4: Data Access Layer (Repositories)
- **Driver:** PyMongo (`pymongo.MongoClient`).
- **Responsibilities:**
  - Isolate all MongoDB collection queries (`find`, `find_one`, `insert_one`, `update_one`, `delete_one`, `aggregate`) from business logic.
  - Convert string IDs to `bson.ObjectId` safely and serialize `_id` back to string identifiers.
  - Enforce default projections (e.g., excluding `password_hash` from standard user queries) and standardized pagination (`skip`, `limit`, `count_documents`).

### Layer 5: Database Layer (MongoDB)
- **Engine:** MongoDB 6.0+.
- **Responsibilities:**
  - Store normalized document collections (`users`, `issues`, `categories`, `locations`, `assignments`, `notifications`, `feedback`, `audit_logs`) connected via `ObjectId` references.
  - Enforce uniqueness constraints (e.g., `users.email`, `issues.issue_number`, `categories.name`) and support fast filtered queries via compound indexes.

---

## 4. End-to-End Issue Lifecycle Workflow

```mermaid
flowchart LR
    S1["1. Student Submits Issue\n(Category, Location, Description, Images)"] --> S2["Status: SUBMITTED\n(Notify Admins + Audit Log)"]
    S2 --> A1{"2. Admin Triage"}
    A1 -- "Invalid / Duplicate" --> R1["Status: REJECTED\n(Notify Student + Audit Log)"]
    A1 -- "Valid Issue" --> A2["Status: ACKNOWLEDGED\n(Set Priority + Audit Log)"]
    A2 --> A3["3. Admin Assigns Staff\n(Create Assignment Doc)"]
    A3 --> A4["Status: ASSIGNED\n(Notify Staff & Student + Audit Log)"]
    A4 --> M1["4. Maintenance Staff Starts Work"]
    M1 --> M2["Status: IN_PROGRESS\n(Notify Student + Audit Log)"]
    M2 --> M3["5. Staff Completes Repair\n(Add Resolution Notes)"]
    M3 --> M4["Status: RESOLVED\n(Set resolved_at, Notify Student & Admin)"]
    M4 --> C1["6. Student Confirms / Admin Closes\n(+ Optional Student Feedback)"]
    C1 --> C2["Status: CLOSED\n(Audit Log)"]
```

---

## 5. Authentication & Authorization Flow

CampusFix uses **stateless JWT Bearer authentication** combined with **role-based dependency injection**:

```mermaid
sequenceDiagram
    actor User
    participant FE as React Frontend
    participant API as FastAPI Auth/Route
    participant Sec as Security & RBAC
    participant DB as MongoDB (users)

    User->>FE: Submit email + password
    FE->>API: POST /api/v1/auth/login
    API->>DB: find_one({ email })
    DB-->>API: User document (with password_hash)
    API->>Sec: verify_password(plain, password_hash)
    Sec-->>API: Valid
    API->>Sec: create_access_token(sub=user_id, role=user.role)
    Sec-->>API: Signed JWT (HS256)
    API-->>FE: 200 OK { access_token, token_type, user }
    FE->>FE: Store token & update AuthContext

    Note over FE,DB: Subsequent Protected Request
    FE->>API: POST /api/v1/assignments (Authorization: Bearer JWT)
    API->>Sec: get_current_user(token)
    Sec->>Sec: Decode & verify JWT signature + exp
    Sec->>DB: find_one({ _id: ObjectId(sub), is_active: true })
    DB-->>Sec: Active User record
    Sec->>Sec: require_roles(["ADMIN"])
    alt Role Authorized
        API-->>FE: 201 Created { assignment }
    else Role Unauthorized
        API-->>FE: 403 Forbidden { error: "INSUFFICIENT_PERMISSIONS" }
    end
```

### Authorization Rules Summary
1. **Authentication (`401 Unauthorized`):** Missing, malformed, expired, or invalid JWT tokens, or deactivated accounts, are rejected before reaching route logic.
2. **Role Authorization (`403 Forbidden`):** `require_roles(...)` validates `current_user.role` against the endpoint's permitted roles.
3. **Resource Ownership Scoping (`403 Forbidden` / filtered queries):**
   - `STUDENT` can only fetch or close issues where `issue.reported_by == current_user._id`.
   - `MAINTENANCE_STAFF` can only fetch or update issues where `issue.assigned_to == current_user._id`.
   - `ADMIN` has campus-wide read and management access.

---

## 6. Data Flow & Centralized Error Handling

### Standard Request Lifecycle
1. **Ingress:** FastAPI parses JSON body / query params using Pydantic models. Validation failures automatically return `422 Unprocessable Entity` (normalized by the validation exception handler).
2. **Auth & RBAC:** Dependencies resolve `current_user` and verify role permissions.
3. **Service Execution:** Service coordinates repository reads/writes, enforces state transitions, and emits notifications/audit logs.
4. **Egress:** Response is serialized via a Pydantic response model (`*_Response`), stripping internal fields like `password_hash` and formatting `ObjectId` values as strings.

### Unified Error Envelope
All non-2xx API responses follow a consistent structure:

```json
{
  "error": {
    "code": "INVALID_STATUS_TRANSITION",
    "message": "Cannot transition issue from SUBMITTED directly to RESOLVED.",
    "details": {
      "current_status": "SUBMITTED",
      "requested_status": "RESOLVED",
      "allowed_transitions": ["ACKNOWLEDGED", "REJECTED"]
    }
  }
}
```

Custom domain exceptions (`AppException`, `NotFoundException`, `UnauthorizedException`, `ForbiddenException`, `ConflictException`, `ValidationDomainException`) are registered on the FastAPI app instance so route handlers remain clean and free of boilerplate `try/except` blocks.

---

## 7. Key Architectural Decisions & Trade-offs

| Decision | Choice | Alternative Considered | Rationale |
| --- | --- | --- | --- |
| **Database Model** | MongoDB with `ObjectId` references | SQL (PostgreSQL) or heavy embedding | Required MongoDB stack; referencing keeps `issues`, `users`, `assignments`, and `audit_logs` unbounded and independently queryable |
| **Auth Mechanism** | Stateless JWT (`HS256`) | Server-side Redis sessions | Keeps starter architecture lightweight with zero extra cache infrastructure; easy to add token revocation list later if needed |
| **Sync Driver** | PyMongo | Motor (async) | Matches specified stack (`PyMongo`) and avoids async/sync mixing complexity; FastAPI executes sync routes in a threadpool safely |
| **Notifications** | MongoDB `notifications` collection | External push/email broker | Meets v1 requirements without external dependencies; easily extensible via a worker queue later |
| **File Attachments** | Metadata in `issues.attachments` + validated storage path | Storing binary blobs in MongoDB GridFS | Keeps issue documents compact; storage adapter can move from local disk to S3/Blob storage without schema changes |
