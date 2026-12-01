# 04 — REST API Documentation

## 1. API Conventions

- **Base URL:** `/api/v1`
- **Content Type:** `application/json` (except image upload endpoints or multipart extensions using `multipart/form-data`)
- **Authentication:** Stateless JWT Bearer Token via `Authorization: Bearer <access_token>`
- **OpenAPI / Swagger:** Live interactive schema exposed at `/docs`, `/redoc`, and `/openapi.json`.

### Standard Pagination Envelope
All collection listing endpoints support `page` (default `1`, min `1`) and `limit` (default `20`, max `100`):

```json
{
  "items": [],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 42,
    "total_pages": 3
  }
}
```

### Standard Error Response Envelope
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "You do not have permission to perform this action.",
    "details": null
  }
}
```

### Consistent HTTP Status Codes
| Status Code | Meaning |
| --- | --- |
| `200 OK` | Successful read or update |
| `201 Created` | Resource successfully created |
| `204 No Content` | Successful deletion with empty body |
| `400 Bad Request` | Malformed ObjectId or domain rule violation |
| `401 Unauthorized` | Missing, expired, or invalid JWT token / bad credentials |
| `403 Forbidden` | Authenticated user lacks required role or resource ownership |
| `404 Not Found` | Referenced entity does not exist |
| `409 Conflict` | Duplicate unique field (e.g., email, category name, duplicate feedback) |
| `422 Unprocessable Entity` | Pydantic schema or query validation failure |

---

## 2. RBAC & Endpoint Permission Review

Careful role scoping is enforced across shared endpoints to prevent horizontal or vertical privilege escalation:

| Endpoint | Role Scoping & Security Guardrails |
| --- | --- |
| `POST /api/v1/auth/register` | Public signup **always** assigns `role = STUDENT`. `ADMIN` and `MAINTENANCE_STAFF` accounts are provisioned by administrators (`POST /api/v1/users` or seeded). |
| `GET /api/v1/users/{user_id}` & `PATCH /api/v1/users/{user_id}` | `ADMIN` can inspect/update any user (including `role`, `is_active`, `department`). Non-admin users may only access/update their own `user_id`, restricted to `name` and `department`. |
| `DELETE /api/v1/users/{user_id}` | Restricted strictly to `ADMIN` (soft-deactivates or deletes non-self account). |
| `POST /api/v1/issues` | Restricted to `STUDENT` (issue reporter is always derived from `current_user._id`, never trusted from request body). |
| `GET /api/v1/issues` | **Scoped by role:** `STUDENT` receives only issues where `reported_by == current_user._id`; `MAINTENANCE_STAFF` receives only issues where `assigned_to == current_user._id`; `ADMIN` receives all issues with full filters. |
| `GET /api/v1/issues/{issue_id}` | **Ownership check:** `STUDENT` only if `reported_by == current_user._id`; `MAINTENANCE_STAFF` only if `assigned_to == current_user._id`; `ADMIN` unrestricted. |
| `PATCH /api/v1/issues/{issue_id}` | **Field & transition scoping:** `ADMIN` can update `priority`, `status` (`ACKNOWLEDGED`, `REJECTED`, `CLOSED`, etc.). `MAINTENANCE_STAFF` can only update assigned issues (`ASSIGNED → IN_PROGRESS → RESOLVED` + `resolution_notes`). `STUDENT` can only edit `title`/`description` while `SUBMITTED` or confirm closure (`RESOLVED → CLOSED`). |
| `DELETE /api/v1/issues/{issue_id}` | Restricted to `ADMIN` only to preserve audit integrity. |
| `GET /api/v1/assignments` | `ADMIN` sees all assignments; `MAINTENANCE_STAFF` sees only assignments where `staff_id == current_user._id`; `STUDENT` receives `403`. |
| `PATCH /api/v1/assignments/{assignment_id}` | `ADMIN` or the assigned `MAINTENANCE_STAFF` (`staff_id == current_user._id`) for updating `notes` / `status`. |

### Justified Additional Endpoints
To satisfy all functional requirements cleanly without violating REST semantics:
1. `GET /api/v1/health` — Public infrastructure readiness check.
2. `PATCH /api/v1/locations/{location_id}` — Complements `PATCH /api/v1/categories/{category_id}` for the Admin "Categories and Locations Management" screen.
3. `GET /api/v1/audit-logs` — Exposes the `audit_logs` collection to `ADMIN` for issue history and compliance oversight.
4. `POST /api/v1/users` — Allows `ADMIN` to provision `MAINTENANCE_STAFF` and `ADMIN` accounts (since public registration creates `STUDENT` accounts only).

---

## 3. Endpoint Specifications

### 3.1 System Health

#### `GET /api/v1/health`
- **Purpose:** Verify API process readiness and MongoDB connectivity status.
- **Auth Required:** No | **Role:** Public
- **Response (`200 OK`):**
```json
{
  "status": "ok",
  "service": "CampusFix API",
  "version": "1.0.0",
  "database": "connected"
}
```

---

### 3.2 Authentication (`/api/v1/auth`)

#### `POST /api/v1/auth/register`
- **Purpose:** Register a new student account.
- **Auth Required:** No | **Role:** Public (creates `STUDENT` only)
- **Request Body:**
```json
{
  "name": "Aarav Sharma",
  "email": "aarav.sharma@campus.edu",
  "password": "StrongPassword!2026",
  "department": "Computer Science"
}
```
- **Response (`201 Created`):**
```json
{
  "id": "674b1a20c8a1f20012a00001",
  "name": "Aarav Sharma",
  "email": "aarav.sharma@campus.edu",
  "role": "STUDENT",
  "department": "Computer Science",
  "is_active": true,
  "created_at": "2026-09-01T08:30:00Z"
}
```
- **Errors:** `409 Conflict` (email already exists), `422 Unprocessable Entity`.

#### `POST /api/v1/auth/login`
- **Purpose:** Authenticate user credentials and issue a JWT access token.
- **Auth Required:** No | **Role:** Public
- **Request Body:**
```json
{
  "email": "aarav.sharma@campus.edu",
  "password": "StrongPassword!2026"
}
```
- **Response (`200 OK`):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "user": {
    "id": "674b1a20c8a1f20012a00001",
    "name": "Aarav Sharma",
    "email": "aarav.sharma@campus.edu",
    "role": "STUDENT",
    "department": "Computer Science"
  }
}
```
- **Errors:** `401 Unauthorized` (invalid credentials or inactive user), `422 Unprocessable Entity`.

#### `GET /api/v1/auth/me`
- **Purpose:** Retrieve the currently authenticated user's profile.
- **Auth Required:** Yes | **Role:** `STUDENT`, `ADMIN`, `MAINTENANCE_STAFF`
- **Response (`200 OK`):** User profile object (without `password_hash`).
- **Errors:** `401 Unauthorized`.

---

### 3.3 Users (`/api/v1/users`)

#### `GET /api/v1/users`
- **Purpose:** List campus user accounts with filtering and pagination.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Query Params:** `role` (`STUDENT | ADMIN | MAINTENANCE_STAFF`), `is_active` (`bool`), `search` (`string`), `page`, `limit`.
- **Response (`200 OK`):** Paginated list of user summaries.
- **Errors:** `401 Unauthorized`, `403 Forbidden`.

#### `POST /api/v1/users` *(Justified Addition)*
- **Purpose:** Allow administrators to provision `MAINTENANCE_STAFF` or `ADMIN` accounts.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Request Body:** `{ "name", "email", "password", "role", "department" }`
- **Response (`201 Created`):** Created user profile.
- **Errors:** `401`, `403`, `409 Conflict`, `422`.

#### `GET /api/v1/users/{user_id}`
- **Purpose:** Fetch a single user's profile.
- **Auth Required:** Yes | **Role:** `ADMIN` (any user) or Self (`STUDENT`/`MAINTENANCE_STAFF` own ID only)
- **Path Params:** `user_id` (`ObjectId` string)
- **Response (`200 OK`):** User profile object.
- **Errors:** `400 Bad Request`, `401`, `403`, `404 Not Found`.

#### `PATCH /api/v1/users/{user_id}`
- **Purpose:** Update user details (`ADMIN` may update `name`, `department`, `role`, `is_active`; non-admin self may only update `name`, `department`).
- **Auth Required:** Yes | **Role:** `ADMIN` or Self (restricted fields)
- **Path Params:** `user_id`
- **Request Body:**
```json
{
  "name": "Rohan Verma",
  "department": "Electrical Maintenance",
  "is_active": true
}
```
- **Response (`200 OK`):** Updated user profile.
- **Errors:** `400`, `401`, `403`, `404`.

#### `DELETE /api/v1/users/{user_id}`
- **Purpose:** Deactivate or delete a user account.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Path Params:** `user_id`
- **Response (`204 No Content`):** Empty body.
- **Errors:** `400` (e.g., admin attempting to delete own account), `401`, `403`, `404`.

---

### 3.4 Issues (`/api/v1/issues`)

#### `POST /api/v1/issues`
- **Purpose:** Submit a new campus maintenance issue. Generates `issue_number`, sets status to `SUBMITTED`, notifies admins, and records an audit log.
- **Auth Required:** Yes | **Role:** `STUDENT`
- **Request Body:**
```json
{
  "title": "Leaking ceiling pipe in Lecture Hall 204",
  "description": "Water is dripping continuously near the projector mount onto the front row desks.",
  "category_id": "674b1001c8a1f20012c00002",
  "location_id": "674b1205c8a1f20012d00011",
  "attachments": [
    {
      "filename": "leak_lh204.jpg",
      "url": "/uploads/issues/temp/leak_lh204.jpg",
      "content_type": "image/jpeg",
      "size_bytes": 412890
    }
  ]
}
```
- **Response (`201 Created`):** Full created issue document including `issue_number: "CF-2026-0042"`, `status: "SUBMITTED"`, `priority: "MEDIUM"`.
- **Errors:** `401`, `403`, `404` (invalid category/location), `422`.

#### `GET /api/v1/issues`
- **Purpose:** List issues with role-scoped visibility, search, filtering, and pagination.
- **Auth Required:** Yes | **Role:** `STUDENT` (own), `MAINTENANCE_STAFF` (assigned), `ADMIN` (all)
- **Query Params:** `status`, `priority`, `category_id`, `location_id`, `assigned_to` (`ADMIN` only), `search`, `page`, `limit`, `sort_by` (`created_at | updated_at | priority`), `sort_order` (`asc | desc`).
- **Response (`200 OK`):** Paginated list of issues.
- **Errors:** `401`, `422`.

#### `GET /api/v1/issues/{issue_id}`
- **Purpose:** Retrieve full details for a single issue (including attachments, resolution notes, and metadata).
- **Auth Required:** Yes | **Role:** `ADMIN`, reporting `STUDENT`, or assigned `MAINTENANCE_STAFF`
- **Path Params:** `issue_id`
- **Response (`200 OK`):** Issue detail object.
- **Errors:** `400`, `401`, `403`, `404`.

#### `PATCH /api/v1/issues/{issue_id}`
- **Purpose:** Update issue fields or transition workflow status according to role permissions.
- **Auth Required:** Yes | **Role:** `ADMIN`, assigned `MAINTENANCE_STAFF`, or reporting `STUDENT` (strictly scoped)
- **Path Params:** `issue_id`
- **Request Body:**
```json
{
  "status": "RESOLVED",
  "resolution_notes": "Replaced leaking PVC elbow joint and verified pressure."
}
```
- **Response (`200 OK`):** Updated issue document.
- **Errors:** `400` (invalid transition), `401`, `403` (unauthorized field/transition for role), `404`, `422`.

#### `DELETE /api/v1/issues/{issue_id}`
- **Purpose:** Remove an erroneous or test issue record.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Path Params:** `issue_id`
- **Response (`204 No Content`):** Empty body.
- **Errors:** `400`, `401`, `403`, `404`.

---

### 3.5 Assignments (`/api/v1/assignments`)

#### `POST /api/v1/assignments`
- **Purpose:** Assign (or reassign) an issue to a `MAINTENANCE_STAFF` user. Transitions issue status to `ASSIGNED`, updates `issues.assigned_to`, creates an `assignments` record, notifies staff & student, and logs to `audit_logs`.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Request Body:**
```json
{
  "issue_id": "674b1f88c8a1f20012b00042",
  "staff_id": "674b1a99c8a1f20012a00008",
  "notes": "Inspect ceiling valve above row 1 before afternoon lecture."
}
```
- **Response (`201 Created`):** Created assignment document.
- **Errors:** `400` (issue in terminal state or target user is not `MAINTENANCE_STAFF`), `401`, `403`, `404`, `422`.

#### `GET /api/v1/assignments`
- **Purpose:** List assignments (`ADMIN` sees all; `MAINTENANCE_STAFF` sees own).
- **Auth Required:** Yes | **Role:** `ADMIN`, `MAINTENANCE_STAFF`
- **Query Params:** `issue_id`, `staff_id` (`ADMIN` only), `status`, `page`, `limit`.
- **Response (`200 OK`):** Paginated list of assignment documents.
- **Errors:** `401`, `403`.

#### `PATCH /api/v1/assignments/{assignment_id}`
- **Purpose:** Update assignment progress notes or assignment status.
- **Auth Required:** Yes | **Role:** `ADMIN` or assigned `MAINTENANCE_STAFF`
- **Path Params:** `assignment_id`
- **Request Body:**
```json
{
  "status": "COMPLETED",
  "notes": "Valve replacement finished; awaiting student confirmation."
}
```
- **Response (`200 OK`):** Updated assignment document.
- **Errors:** `400`, `401`, `403`, `404`, `422`.

---

### 3.6 Categories (`/api/v1/categories`)

#### `GET /api/v1/categories`
- **Purpose:** Retrieve maintenance categories.
- **Auth Required:** Yes | **Role:** `STUDENT`, `ADMIN`, `MAINTENANCE_STAFF`
- **Query Params:** `is_active` (`bool`), `page`, `limit`.
- **Response (`200 OK`):** Paginated list of categories.

#### `POST /api/v1/categories`
- **Purpose:** Create a new issue category.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Request Body:** `{ "name": "HVAC & Air Conditioning", "description": "AC units, vents, thermostats" }`
- **Response (`201 Created`):** Created category document.
- **Errors:** `401`, `403`, `409 Conflict`, `422`.

#### `PATCH /api/v1/categories/{category_id}`
- **Purpose:** Update category name, description, or active status.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Path Params:** `category_id`
- **Request Body:** `{ "description": "Updated description", "is_active": false }`
- **Response (`200 OK`):** Updated category document.
- **Errors:** `400`, `401`, `403`, `404`, `409`.

---

### 3.7 Locations (`/api/v1/locations`)

#### `GET /api/v1/locations`
- **Purpose:** Retrieve standardized campus locations.
- **Auth Required:** Yes | **Role:** `STUDENT`, `ADMIN`, `MAINTENANCE_STAFF`
- **Query Params:** `building`, `is_active`, `page`, `limit`.
- **Response (`200 OK`):** Paginated list of locations.

#### `POST /api/v1/locations`
- **Purpose:** Add a new campus building/floor/room location.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Request Body:** `{ "building": "Academic Block B", "floor": "2nd Floor", "room_or_area": "Lecture Hall 204", "code": "ABB-2F-LH204" }`
- **Response (`201 Created`):** Created location document.
- **Errors:** `401`, `403`, `409 Conflict` (duplicate `code`), `422`.

#### `PATCH /api/v1/locations/{location_id}` *(Justified Addition)*
- **Purpose:** Update or deactivate an existing location record.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Path Params:** `location_id`
- **Response (`200 OK`):** Updated location document.

---

### 3.8 Notifications (`/api/v1/notifications`)

#### `GET /api/v1/notifications`
- **Purpose:** Fetch in-app notifications belonging to the authenticated user.
- **Auth Required:** Yes | **Role:** `STUDENT`, `ADMIN`, `MAINTENANCE_STAFF` (scoped to `recipient_id == current_user._id`)
- **Query Params:** `is_read` (`bool`), `page`, `limit`.
- **Response (`200 OK`):** Paginated notifications + `unread_count`.

#### `PATCH /api/v1/notifications/{notification_id}/read`
- **Purpose:** Mark a notification owned by the current user as read.
- **Auth Required:** Yes | **Role:** Notification Owner (`STUDENT`, `ADMIN`, `MAINTENANCE_STAFF`)
- **Path Params:** `notification_id`
- **Response (`200 OK`):** `{ "id": "...", "is_read": true, "read_at": "2026-10-12T12:00:00Z" }`.
- **Errors:** `400`, `401`, `403` (if notification belongs to another user), `404`.

---

### 3.9 Feedback (`/api/v1/feedback`)

#### `POST /api/v1/feedback`
- **Purpose:** Submit a 1–5 rating and comment for a `RESOLVED` or `CLOSED` issue.
- **Auth Required:** Yes | **Role:** `STUDENT` (must be original `reported_by` of the issue)
- **Request Body:**
```json
{
  "issue_id": "674b1f88c8a1f20012b00042",
  "rating": 5,
  "comment": "Pipe joint was replaced quickly and the hall was cleaned before next class."
}
```
- **Response (`201 Created`):** Created feedback document.
- **Errors:** `400` (issue not yet `RESOLVED`/`CLOSED`), `401`, `403` (not reporter), `404`, `409 Conflict` (feedback already submitted), `422`.

#### `GET /api/v1/feedback/{issue_id}`
- **Purpose:** View feedback associated with an issue.
- **Auth Required:** Yes | **Role:** `ADMIN`, assigned `MAINTENANCE_STAFF`, or reporting `STUDENT`
- **Path Params:** `issue_id`
- **Response (`200 OK`):** Feedback document.
- **Errors:** `400`, `401`, `403`, `404`.

---

### 3.10 Analytics (`/api/v1/analytics`) & Audit Logs

#### `GET /api/v1/analytics/overview`
- **Purpose:** Return high-level KPI counts (total, pending/submitted, in-progress, resolved, closed, average rating).
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Response (`200 OK`):**
```json
{
  "total_issues": 148,
  "pending_issues": 24,
  "in_progress_issues": 31,
  "resolved_issues": 85,
  "rejected_issues": 8,
  "average_feedback_rating": 4.4
}
```

#### `GET /api/v1/analytics/issues-by-category`
- **Purpose:** Aggregate issue counts grouped by category (plus optional location breakdown).
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Query Params:** `start_date`, `end_date`.
- **Response (`200 OK`):** `[{ "category_id": "...", "category_name": "Plumbing", "count": 34 }]`.

#### `GET /api/v1/analytics/issues-by-status`
- **Purpose:** Aggregate issue counts grouped by workflow status.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Response (`200 OK`):** `[{ "status": "SUBMITTED", "count": 14 }, ...]`.

#### `GET /api/v1/analytics/resolution-statistics`
- **Purpose:** Compute average/min/max resolution hours and monthly resolution trends.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Query Params:** `period` (`weekly | monthly`), `months` (`int`, default `6`).
- **Response (`200 OK`):**
```json
{
  "average_resolution_hours": 18.5,
  "median_resolution_hours": 12.0,
  "resolved_last_30_days": 42,
  "by_priority": [
    { "priority": "CRITICAL", "average_hours": 4.2, "count": 6 },
    { "priority": "HIGH", "average_hours": 11.4, "count": 18 }
  ]
}
```

#### `GET /api/v1/audit-logs` *(Justified Addition)*
- **Purpose:** Query immutable audit records for compliance and issue history inspection.
- **Auth Required:** Yes | **Role:** `ADMIN`
- **Query Params:** `issue_id`, `actor_id`, `action`, `page`, `limit`.
- **Response (`200 OK`):** Paginated list of `audit_logs` records.
