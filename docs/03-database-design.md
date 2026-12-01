# 03 — Database Architecture & Design

## 1. MongoDB Design Philosophy

CampusFix uses **MongoDB**, a document-oriented NoSQL database. Unlike a relational SQL database (which relies on rigid tables, foreign-key constraints enforced by the engine, and multi-table `JOIN`s), MongoDB stores BSON documents organized into collections.

### Referencing vs. Embedding Strategy
- **Referenced Documents (`ObjectId`):** Core entities that grow independently, are queried directly, or participate in many-to-one relationships (`users`, `issues`, `categories`, `locations`, `assignments`, `notifications`, `feedback`, `audit_logs`) are stored in separate collections and linked via `ObjectId` references.
- **Why not embed everything inside `issues`?**
  - `audit_logs` and `notifications` can grow large over time; keeping them in dedicated collections prevents `issues` documents from approaching MongoDB's 16 MB document limit and allows direct paginated queries (e.g., "all unread notifications for user X").
  - `assignments` tracks historical reassignments cleanly without bloating the primary `issues` document.
- **Controlled Embedding:** Small, bounded sub-objects tightly coupled to a parent document—such as `issues.attachments` (max 5 image metadata objects per issue)—are embedded directly inside the `issues` document for single-read efficiency.
- **Application-Level Integrity:** Because MongoDB does not enforce cross-collection foreign keys natively, the FastAPI service/repository layer validates referenced `ObjectId` existence prior to writes.

---

## 2. Entity Relationship Diagram (Document References)

```mermaid
erDiagram
    USERS ||--o{ ISSUES : "reports (reported_by)"
    USERS ||--o{ ISSUES : "assigned_to"
    CATEGORIES ||--o{ ISSUES : "categorizes (category_id)"
    LOCATIONS ||--o{ ISSUES : "locates (location_id)"
    ISSUES ||--o{ ASSIGNMENTS : "has (issue_id)"
    USERS ||--o{ ASSIGNMENTS : "assigned_staff (staff_id)"
    USERS ||--o{ ASSIGNMENTS : "assigned_by"
    USERS ||--o{ NOTIFICATIONS : "receives (recipient_id)"
    ISSUES ||--o{ NOTIFICATIONS : "references (issue_id)"
    ISSUES ||--o| FEEDBACK : "receives (issue_id)"
    USERS ||--o{ FEEDBACK : "submitted_by (student_id)"
    ISSUES ||--o{ AUDIT_LOGS : "tracked_in (issue_id)"
    USERS ||--o{ AUDIT_LOGS : "performed_by (actor_id)"

    USERS {
        ObjectId _id PK
        string name
        string email UK
        string password_hash
        string role
        string department
        boolean is_active
        date created_at
        date updated_at
    }

    ISSUES {
        ObjectId _id PK
        string issue_number UK
        string title
        string description
        ObjectId category_id FK
        ObjectId location_id FK
        ObjectId reported_by FK
        ObjectId assigned_to FK
        string priority
        string status
        array attachments
        string resolution_notes
        date created_at
        date updated_at
        date resolved_at
    }

    CATEGORIES {
        ObjectId _id PK
        string name UK
        string description
        boolean is_active
        date created_at
        date updated_at
    }

    LOCATIONS {
        ObjectId _id PK
        string building
        string floor
        string room_or_area
        string code UK
        boolean is_active
        date created_at
        date updated_at
    }

    ASSIGNMENTS {
        ObjectId _id PK
        ObjectId issue_id FK
        ObjectId staff_id FK
        ObjectId assigned_by FK
        string status
        string notes
        date assigned_at
        date updated_at
    }

    NOTIFICATIONS {
        ObjectId _id PK
        ObjectId recipient_id FK
        ObjectId issue_id FK
        string type
        string title
        string message
        boolean is_read
        date created_at
        date read_at
    }

    FEEDBACK {
        ObjectId _id PK
        ObjectId issue_id FK
        ObjectId student_id FK
        int rating
        string comment
        date created_at
    }

    AUDIT_LOGS {
        ObjectId _id PK
        ObjectId actor_id FK
        string actor_role
        string action
        string entity_type
        ObjectId entity_id
        ObjectId issue_id FK
        object previous_state
        object new_state
        string remarks
        date created_at
    }
```

---

## 3. Collection Specifications

> All sample documents below follow **MongoDB Extended JSON v2** (`{"$oid": "..."}` and `{"$date": "..."}`).

---

### 3.1 `users`

**Purpose:** Stores account credentials, role assignments, and profile metadata for Students, Administrators, and Maintenance Staff.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `name` | `string` | Yes | Full display name (2–100 chars) |
| `email` | `string` | Yes | Unique institutional email address (lowercased) |
| `password_hash` | `string` | Yes | Bcrypt hash (never returned in API responses) |
| `role` | `string` | Yes | Enum: `STUDENT`, `ADMIN`, `MAINTENANCE_STAFF` |
| `department` | `string` | No | Academic department (students) or trade unit e.g. `Electrical` (staff) |
| `is_active` | `boolean` | Yes | Soft-activation flag (default `true`) |
| `created_at` | `date` | Yes | UTC creation timestamp |
| `updated_at` | `date` | Yes | UTC last-update timestamp |

**References:** Referenced by `issues.reported_by`, `issues.assigned_to`, `assignments.staff_id`, `assignments.assigned_by`, `notifications.recipient_id`, `feedback.student_id`, and `audit_logs.actor_id`.

**Indexes:**
- `{ "email": 1 }` — **Unique** (login & duplicate registration check)
- `{ "role": 1, "is_active": 1 }` — Staff directory & user management filtering

**Sample Document:**
```json
{
  "_id": { "$oid": "674b1a20c8a1f20012a00001" },
  "name": "Aarav Sharma",
  "email": "aarav.sharma@campus.edu",
  "password_hash": "$2b$12$KIX9v8ExampleBcryptHashStringPlaceHolder00000000000",
  "role": "STUDENT",
  "department": "Computer Science",
  "is_active": true,
  "created_at": { "$date": "2026-09-01T08:30:00Z" },
  "updated_at": { "$date": "2026-09-01T08:30:00Z" }
}
```

---

### 3.2 `issues`

**Purpose:** Central collection storing campus maintenance complaints, current lifecycle status, priority, ownership, and embedded attachment metadata.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `issue_number` | `string` | Yes | Unique human-readable key (e.g., `CF-2026-0042`) |
| `title` | `string` | Yes | Concise issue summary (5–150 chars) |
| `description` | `string` | Yes | Detailed problem description (10–2000 chars) |
| `category_id` | `ObjectId` | Yes | Reference to `categories._id` |
| `location_id` | `ObjectId` | Yes | Reference to `locations._id` |
| `reported_by` | `ObjectId` | Yes | Reference to `users._id` (`STUDENT`) |
| `assigned_to` | `ObjectId \| null` | No | Reference to `users._id` (`MAINTENANCE_STAFF`), `null` until assigned |
| `priority` | `string` | Yes | Enum: `LOW`, `MEDIUM`, `HIGH`, `CRITICAL` (default `MEDIUM`) |
| `status` | `string` | Yes | Enum: `SUBMITTED`, `ACKNOWLEDGED`, `ASSIGNED`, `IN_PROGRESS`, `RESOLVED`, `CLOSED`, `REJECTED` |
| `attachments` | `array<object>` | Yes | Embedded metadata list (max 5): `{ filename, url, content_type, size_bytes, uploaded_at }` |
| `resolution_notes` | `string \| null` | No | Summary recorded by staff upon resolution |
| `created_at` | `date` | Yes | UTC creation timestamp |
| `updated_at` | `date` | Yes | UTC last-update timestamp |
| `resolved_at` | `date \| null` | No | UTC timestamp when status transitions to `RESOLVED` |

**References:** References `categories._id`, `locations._id`, and `users._id` (`reported_by`, `assigned_to`). Referenced by `assignments`, `notifications`, `feedback`, and `audit_logs`.

**Indexes:**
- `{ "issue_number": 1 }` — **Unique**
- `{ "reported_by": 1, "created_at": -1 }` — Student "My Issues" listing
- `{ "assigned_to": 1, "status": 1 }` — Maintenance staff queue
- `{ "status": 1, "priority": 1, "created_at": -1 }` — Admin triage & filtering
- `{ "category_id": 1, "location_id": 1 }` — Analytics aggregation
- `{ "title": "text", "description": "text" }` — Text search support

**Sample Document:**
```json
{
  "_id": { "$oid": "674b1f88c8a1f20012b00042" },
  "issue_number": "CF-2026-0042",
  "title": "Leaking ceiling pipe in Lecture Hall 204",
  "description": "Water is dripping continuously near the projector mount onto the front row desks.",
  "category_id": { "$oid": "674b1001c8a1f20012c00002" },
  "location_id": { "$oid": "674b1205c8a1f20012d00011" },
  "reported_by": { "$oid": "674b1a20c8a1f20012a00001" },
  "assigned_to": { "$oid": "674b1a99c8a1f20012a00008" },
  "priority": "HIGH",
  "status": "IN_PROGRESS",
  "attachments": [
    {
      "filename": "leak_lh204.jpg",
      "url": "/uploads/issues/CF-2026-0042/leak_lh204.jpg",
      "content_type": "image/jpeg",
      "size_bytes": 412890,
      "uploaded_at": { "$date": "2026-10-12T09:15:00Z" }
    }
  ],
  "resolution_notes": null,
  "created_at": { "$date": "2026-10-12T09:15:00Z" },
  "updated_at": { "$date": "2026-10-12T11:05:00Z" },
  "resolved_at": null
}
```

---

### 3.3 `categories`

**Purpose:** Master taxonomy of campus maintenance issue types (e.g., Electrical, Plumbing, IT & Network, Carpentry, Housekeeping).

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `name` | `string` | Yes | Unique category name (2–60 chars) |
| `description` | `string` | No | Scope description for students and admins |
| `is_active` | `boolean` | Yes | Controls visibility in new issue forms (default `true`) |
| `created_at` | `date` | Yes | UTC creation timestamp |
| `updated_at` | `date` | Yes | UTC last-update timestamp |

**References:** Referenced by `issues.category_id`.

**Indexes:**
- `{ "name": 1 }` — **Unique**
- `{ "is_active": 1 }` — Active category dropdown queries

**Sample Document:**
```json
{
  "_id": { "$oid": "674b1001c8a1f20012c00002" },
  "name": "Plumbing",
  "description": "Water leaks, blocked drains, restroom fixtures, and pipe repairs.",
  "is_active": true,
  "created_at": { "$date": "2026-08-15T10:00:00Z" },
  "updated_at": { "$date": "2026-08-15T10:00:00Z" }
}
```

---

### 3.4 `locations`

**Purpose:** Standardized directory of campus buildings, floors, and rooms/zones to avoid inconsistent free-text location names.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `building` | `string` | Yes | Building or block name (e.g., `Academic Block B`) |
| `floor` | `string` | Yes | Floor identifier (e.g., `2nd Floor`, `Ground`) |
| `room_or_area` | `string` | Yes | Specific room, lab, corridor, or outdoor zone |
| `code` | `string` | Yes | Unique short code (e.g., `ABB-2F-LH204`) |
| `is_active` | `boolean` | Yes | Controls availability in intake dropdowns |
| `created_at` | `date` | Yes | UTC creation timestamp |
| `updated_at` | `date` | Yes | UTC last-update timestamp |

**References:** Referenced by `issues.location_id`.

**Indexes:**
- `{ "code": 1 }` — **Unique**
- `{ "building": 1, "floor": 1 }` — Cascading location filter queries

**Sample Document:**
```json
{
  "_id": { "$oid": "674b1205c8a1f20012d00011" },
  "building": "Academic Block B",
  "floor": "2nd Floor",
  "room_or_area": "Lecture Hall 204",
  "code": "ABB-2F-LH204",
  "is_active": true,
  "created_at": { "$date": "2026-08-15T10:05:00Z" },
  "updated_at": { "$date": "2026-08-15T10:05:00Z" }
}
```

---

### 3.5 `assignments`

**Purpose:** Records each staff assignment event for an issue, preserving assignment history even if an issue is later reassigned to another technician.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `issue_id` | `ObjectId` | Yes | Reference to `issues._id` |
| `staff_id` | `ObjectId` | Yes | Reference to `users._id` (`MAINTENANCE_STAFF`) |
| `assigned_by` | `ObjectId` | Yes | Reference to `users._id` (`ADMIN`) |
| `status` | `string` | Yes | Enum: `ACTIVE`, `REASSIGNED`, `COMPLETED`, `CANCELLED` |
| `notes` | `string \| null` | No | Admin dispatch instructions or staff progress notes |
| `assigned_at` | `date` | Yes | UTC timestamp of assignment creation |
| `updated_at` | `date` | Yes | UTC timestamp of last assignment update |

**References:** References `issues._id`, `users._id` (`staff_id`, `assigned_by`).

**Indexes:**
- `{ "issue_id": 1, "assigned_at": -1 }` — Issue assignment history lookup
- `{ "staff_id": 1, "status": 1 }` — Technician active workload query

**Sample Document:**
```json
{
  "_id": { "$oid": "674b2110c8a1f20012e00019" },
  "issue_id": { "$oid": "674b1f88c8a1f20012b00042" },
  "staff_id": { "$oid": "674b1a99c8a1f20012a00008" },
  "assigned_by": { "$oid": "674b1a05c8a1f20012a00002" },
  "status": "ACTIVE",
  "notes": "Inspect ceiling valve above row 1 before afternoon lecture.",
  "assigned_at": { "$date": "2026-10-12T10:20:00Z" },
  "updated_at": { "$date": "2026-10-12T10:20:00Z" }
}
```

---

### 3.6 `notifications`

**Purpose:** Stores in-app alerts delivered to students, administrators, and maintenance staff upon key lifecycle events.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `recipient_id` | `ObjectId` | Yes | Reference to `users._id` |
| `issue_id` | `ObjectId \| null` | No | Reference to `issues._id` |
| `type` | `string` | Yes | Enum: `ISSUE_SUBMITTED`, `ISSUE_ASSIGNED`, `STATUS_CHANGED`, `ISSUE_RESOLVED`, `FEEDBACK_RECEIVED` |
| `title` | `string` | Yes | Short notification heading |
| `message` | `string` | Yes | Human-readable notification body |
| `is_read` | `boolean` | Yes | Read status flag (default `false`) |
| `created_at` | `date` | Yes | UTC creation timestamp |
| `read_at` | `date \| null` | No | UTC timestamp when marked as read |

**References:** References `users._id` (`recipient_id`) and `issues._id`.

**Indexes:**
- `{ "recipient_id": 1, "is_read": 1, "created_at": -1 }` — Notification bell & unread badge count

**Sample Document:**
```json
{
  "_id": { "$oid": "674b2115c8a1f20012f00105" },
  "recipient_id": { "$oid": "674b1a99c8a1f20012a00008" },
  "issue_id": { "$oid": "674b1f88c8a1f20012b00042" },
  "type": "ISSUE_ASSIGNED",
  "title": "New Maintenance Assignment: CF-2026-0042",
  "message": "You have been assigned to 'Leaking ceiling pipe in Lecture Hall 204' (Priority: HIGH).",
  "is_read": false,
  "created_at": { "$date": "2026-10-12T10:20:01Z" },
  "read_at": null
}
```

---

### 3.7 `feedback`

**Purpose:** Captures post-resolution ratings and comments from the reporting student once an issue reaches `RESOLVED` or `CLOSED`.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `issue_id` | `ObjectId` | Yes | Unique reference to `issues._id` (one feedback per issue) |
| `student_id` | `ObjectId` | Yes | Reference to `users._id` (must match `issue.reported_by`) |
| `rating` | `integer` | Yes | Satisfaction score from `1` to `5` |
| `comment` | `string \| null` | No | Optional qualitative feedback (max 1000 chars) |
| `created_at` | `date` | Yes | UTC submission timestamp |

**References:** References `issues._id` (1-to-1) and `users._id` (`student_id`).

**Indexes:**
- `{ "issue_id": 1 }` — **Unique** (prevents duplicate feedback per issue)
- `{ "student_id": 1, "created_at": -1 }` — Student feedback history

**Sample Document:**
```json
{
  "_id": { "$oid": "674b3010c8a1f20012a10009" },
  "issue_id": { "$oid": "674b1f88c8a1f20012b00042" },
  "student_id": { "$oid": "674b1a20c8a1f20012a00001" },
  "rating": 5,
  "comment": "Pipe joint was replaced quickly and the hall was cleaned before next class.",
  "created_at": { "$date": "2026-10-13T14:10:00Z" }
}
```

---

### 3.8 `audit_logs`

**Purpose:** Append-only administrative and compliance record capturing all significant state changes, priority adjustments, reassignments, and user management operations.

| Field | Type | Required | Description / Constraints |
| --- | --- | :---: | --- |
| `_id` | `ObjectId` | Yes | Primary document identifier |
| `actor_id` | `ObjectId` | Yes | Reference to `users._id` who triggered the action |
| `actor_role` | `string` | Yes | Role snapshot at time of action |
| `action` | `string` | Yes | Action code (e.g., `ISSUE_CREATED`, `STATUS_CHANGED`, `PRIORITY_UPDATED`, `STAFF_ASSIGNED`, `USER_UPDATED`) |
| `entity_type` | `string` | Yes | Target collection/domain type (`ISSUE`, `ASSIGNMENT`, `USER`, `CATEGORY`, `LOCATION`) |
| `entity_id` | `ObjectId` | Yes | Target document `_id` |
| `issue_id` | `ObjectId \| null` | No | Related `issues._id` for quick issue timeline queries |
| `previous_state` | `object \| null` | No | Snapshot of changed fields prior to mutation |
| `new_state` | `object \| null` | No | Snapshot of changed fields after mutation |
| `remarks` | `string \| null` | No | Optional contextual note (e.g., rejection reason) |
| `created_at` | `date` | Yes | UTC timestamp (immutable) |

**References:** References `users._id` (`actor_id`) and optionally `issues._id` (`issue_id`).

**Indexes:**
- `{ "issue_id": 1, "created_at": -1 }` — Issue timeline history
- `{ "actor_id": 1, "created_at": -1 }` — Actor activity audit
- `{ "action": 1, "created_at": -1 }` — Administrative audit filtering

**Sample Document:**
```json
{
  "_id": { "$oid": "674b2110c8a1f20012f90033" },
  "actor_id": { "$oid": "674b1a05c8a1f20012a00002" },
  "actor_role": "ADMIN",
  "action": "STATUS_CHANGED",
  "entity_type": "ISSUE",
  "entity_id": { "$oid": "674b1f88c8a1f20012b00042" },
  "issue_id": { "$oid": "674b1f88c8a1f20012b00042" },
  "previous_state": { "status": "ACKNOWLEDGED", "assigned_to": null },
  "new_state": { "status": "ASSIGNED", "assigned_to": "674b1a99c8a1f20012a00008" },
  "remarks": "Assigned to plumbing technician on duty.",
  "created_at": { "$date": "2026-10-12T10:20:00Z" }
}
```
