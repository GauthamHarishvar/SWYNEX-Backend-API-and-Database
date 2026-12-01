# 06 — User Workflows & Status State Machine

## 1. Issue Status State Machine

Every issue in CampusFix follows a strictly enforced lifecycle:

`SUBMITTED → ACKNOWLEDGED → ASSIGNED → IN_PROGRESS → RESOLVED → CLOSED`

Invalid or duplicate submissions can be transitioned to `REJECTED` prior to work execution.

```mermaid
stateDiagram-v2
    [*] --> SUBMITTED : Student submits issue
    SUBMITTED --> ACKNOWLEDGED : ADMIN validates issue
    SUBMITTED --> REJECTED : ADMIN rejects invalid/duplicate

    ACKNOWLEDGED --> ASSIGNED : ADMIN assigns Maintenance Staff
    ACKNOWLEDGED --> REJECTED : ADMIN rejects upon review

    ASSIGNED --> IN_PROGRESS : MAINTENANCE_STAFF starts work
    ASSIGNED --> ASSIGNED : ADMIN reassigns to another staff
    ASSIGNED --> REJECTED : ADMIN cancels/rejects

    IN_PROGRESS --> RESOLVED : MAINTENANCE_STAFF resolves + notes
    IN_PROGRESS --> ASSIGNED : ADMIN reassigns if blocked

    RESOLVED --> CLOSED : STUDENT confirms or ADMIN closes
    RESOLVED --> IN_PROGRESS : ADMIN reopens if issue persists

    CLOSED --> [*]
    REJECTED --> [*]
```

---

## 2. Valid Transition & Role Permission Matrix

| From Status | To Status | Permitted Role(s) | Preconditions & Validation | Automated Side Effects |
| --- | --- | --- | --- | --- |
| *(New)* | `SUBMITTED` | `STUDENT` | Valid `category_id` & `location_id` | Generate `issue_number`; notify `ADMIN` users; write `audit_logs` |
| `SUBMITTED` | `ACKNOWLEDGED` | `ADMIN` | Optional priority update | Notify reporting `STUDENT`; write `audit_logs` |
| `SUBMITTED` | `REJECTED` | `ADMIN` | Rejection remarks required | Notify reporting `STUDENT`; write `audit_logs` |
| `ACKNOWLEDGED` | `ASSIGNED` | `ADMIN` | Valid active `MAINTENANCE_STAFF` selected | Create `assignments` doc; set `issues.assigned_to`; notify staff & student; write `audit_logs` |
| `ACKNOWLEDGED` | `REJECTED` | `ADMIN` | Rejection remarks required | Notify reporting `STUDENT`; write `audit_logs` |
| `ASSIGNED` | `ASSIGNED` | `ADMIN` | Reassignment to different active staff | Mark prior assignment `REASSIGNED`; create new `ACTIVE` assignment; notify new staff; write `audit_logs` |
| `ASSIGNED` | `IN_PROGRESS` | `MAINTENANCE_STAFF` | Caller must match `issues.assigned_to` | Notify reporting `STUDENT`; write `audit_logs` |
| `ASSIGNED` | `REJECTED` | `ADMIN` | Rejection remarks required | Mark assignment `CANCELLED`; notify student & staff; write `audit_logs` |
| `IN_PROGRESS` | `RESOLVED` | `MAINTENANCE_STAFF` | Caller matches `assigned_to`; `resolution_notes` required | Set `issues.resolved_at`; mark assignment `COMPLETED`; notify student & admin; write `audit_logs` |
| `IN_PROGRESS` | `ASSIGNED` | `ADMIN` | Reassignment to another technician | Update assignments; notify new staff; write `audit_logs` |
| `RESOLVED` | `CLOSED` | `STUDENT` (owner), `ADMIN` | Student must be `reported_by` | Finalize lifecycle; write `audit_logs` |
| `RESOLVED` | `IN_PROGRESS` | `ADMIN` | Reopen remarks required | Clear `resolved_at`; notify assigned staff & student; write `audit_logs` |

Any transition outside this table is rejected by the service layer with `400 Bad Request` (`INVALID_STATUS_TRANSITION`) or `403 Forbidden`.

---

## 3. Role-Based End-to-End Journeys

### 3.1 Student Journey
1. **Register / Login:** Student registers at `/register` (assigned `STUDENT` role) and logs in at `/login`.
2. **Submit Complaint:** Navigates to **Report New Issue**, selects Category (`Plumbing`), Location (`Academic Block B - LH204`), enters description, attaches photo(s), and submits (`POST /api/v1/issues`).
3. **Track Progress:** Views `CF-2026-0042` on **My Issues** and inspects status updates and notifications as Admin acknowledges and assigns the ticket.
4. **Verify & Feedback:** Once status reaches `RESOLVED`, reviews `resolution_notes`, optionally confirms `CLOSED`, and submits a 1–5 rating + comment via **Feedback Page** (`POST /api/v1/feedback`).

### 3.2 Administrator Journey
1. **Monitor Intake:** Opens **Admin Dashboard** to see newly `SUBMITTED` issues and high-priority counts.
2. **Triage:** Filters **All Issues**, reviews description and attached photos, sets priority (`HIGH`), and moves status to `ACKNOWLEDGED` (or `REJECTED` with reason if duplicate/invalid).
3. **Dispatch Staff:** On **Staff Assignment**, selects a qualified `MAINTENANCE_STAFF` member (`POST /api/v1/assignments`), transitioning the issue to `ASSIGNED`.
4. **Analyze & Audit:** Uses **Analytics Dashboard** to inspect category hotspots and average resolution hours, and **Audit Logs** to trace every status/assignment change.

### 3.3 Maintenance Staff Journey
1. **Review Queue:** Logs in and sees newly assigned work orders in **Staff Dashboard** and **Assigned Issues** (`GET /api/v1/issues`).
2. **Inspect Details:** Opens **Issue Details** to inspect location code (`ABB-2F-LH204`), dispatch notes, and uploaded images.
3. **Start Work:** Transitions status from `ASSIGNED` to `IN_PROGRESS` via **Update Work Status** (`PATCH /api/v1/issues/{id}`).
4. **Resolve:** Completes physical maintenance, enters detailed `resolution_notes`, and transitions status to `RESOLVED`.
