# 05 — Frontend Architecture

## 1. Design Direction & UX Principles

CampusFix adopts a **clean, modern SaaS dashboard aesthetic** designed for rapid triage and clear status visibility across desktop and mobile viewports:

- **Typography:** Clean sans-serif hierarchy (`Inter` / system UI stack) with monospace issue keys (`CF-2026-0042`).
- **Color System:** Slate/neutral surfaces (`#F8FAFC`, `#FFFFFF`), deep indigo/blue primary actions (`#2563EB`), and semantic status badges (`SUBMITTED` blue, `ACKNOWLEDGED` indigo, `ASSIGNED` violet, `IN_PROGRESS` amber, `RESOLVED` emerald, `CLOSED` slate, `REJECTED` rose).
- **Layout Pattern:** Collapsible fixed left sidebar + top utility bar (page title, notification bell badge, user role pill) + responsive card/table workspace.
- **Accessibility:** Keyboard-navigable controls, semantic `<main>`, `<nav>`, `<aside>` landmarks, clear form validation messages, and accessible contrast ratios.

---

## 2. Screen Inventory & Purpose (22 Screens)

### 2.1 Public Screens (3)
| Screen | Route | Purpose |
| --- | --- | --- |
| **Landing Page** | `/` | Introduces CampusFix, highlights role capabilities, workflow steps, and provides Login/Register CTAs. |
| **Login Page** | `/login` | Authenticates existing Students, Administrators, and Staff and redirects to role-specific dashboard. |
| **Registration Page** | `/register` | Self-service account creation for Students (role fixed to `STUDENT`). |

### 2.2 Student Portal Screens (7)
| Screen | Route | Purpose |
| --- | --- | --- |
| **Student Dashboard** | `/student/dashboard` | Summary KPIs (open, in-progress, resolved issues), recent complaints, quick "Report Issue" CTA. |
| **Report New Issue** | `/student/report` | Form with title, category selector, building/room selector, description, and image upload preview. |
| **My Issues** | `/student/issues` | Searchable, status-filterable table of complaints submitted by the logged-in student. |
| **Issue Details** | `/student/issues/:issueId` | Full complaint metadata, uploaded images, status stepper, resolution notes, and confirm-close/feedback trigger. |
| **Notification Center** | `/student/notifications` | Chronological list of status alerts with "Mark as Read" controls. |
| **Feedback Page** | `/student/feedback` | Submit 1–5 star rating and comments on `RESOLVED`/`CLOSED` issues and view submitted feedback. |
| **Profile Page** | `/student/profile` | View account details and update editable profile fields (`name`, `department`). |

### 2.3 Administrator Portal Screens (7)
| Screen | Route | Purpose |
| --- | --- | --- |
| **Admin Dashboard** | `/admin/dashboard` | Campus-wide KPI overview, urgent unassigned issues queue, and mini status distribution chart. |
| **All Issues** | `/admin/issues` | Master searchable table with multi-facet filtering (category, location, priority, status). |
| **Issue Management** | `/admin/issues/:issueId` | Triage workspace: acknowledge/reject issue, change priority, inspect history/audit trail, and override/close status. |
| **Staff Assignment** | `/admin/assignments` | Dispatch panel matching unassigned or escalated issues to active `MAINTENANCE_STAFF` with workload visibility. |
| **User Management** | `/admin/users` | Create staff/admin accounts, filter users by role, edit departments, and activate/deactivate accounts. |
| **Categories & Locations** | `/admin/taxonomy` | Manage master lists of maintenance categories and standardized campus building/room locations. |
| **Analytics Dashboard** | `/admin/analytics` | Interactive Recharts bar, donut, and trend charts (issues by category, location, status, and resolution time metrics). |

### 2.4 Maintenance Staff Portal Screens (5)
| Screen | Route | Purpose |
| --- | --- | --- |
| **Staff Dashboard** | `/staff/dashboard` | Assigned workload KPIs (assigned, in progress, resolved) and high-priority task queue. |
| **Assigned Issues** | `/staff/issues` | Filtered list of issues currently assigned to the logged-in technician. |
| **Issue Details** | `/staff/issues/:issueId` | View problem description, exact location code, reporter details, and attachment photos. |
| **Update Work Status** | `/staff/issues/:issueId/update` | Focused action screen/panel to transition `ASSIGNED → IN_PROGRESS → RESOLVED` and enter mandatory resolution notes. |
| **Profile Page** | `/staff/profile` | View technician role/trade unit and update personal contact/department details. |

---

## 3. Component Hierarchy & Routing Architecture

```text
App
├── AuthProvider (AuthContext)
└── BrowserRouter
    ├── Public Routes
    │   ├── /                -> LandingPage
    │   ├── /login           -> LoginPage
    │   └── /register        -> RegisterPage
    ├── ProtectedRoute(allowedRoles=["STUDENT"]) -> DashboardLayout
    │   ├── /student/dashboard
    │   ├── /student/report
    │   ├── /student/issues
    │   ├── /student/issues/:issueId
    │   ├── /student/notifications
    │   ├── /student/feedback
    │   └── /student/profile
    ├── ProtectedRoute(allowedRoles=["ADMIN"]) -> DashboardLayout
    │   ├── /admin/dashboard
    │   ├── /admin/issues
    │   ├── /admin/issues/:issueId
    │   ├── /admin/assignments
    │   ├── /admin/users
    │   ├── /admin/taxonomy
    │   └── /admin/analytics
    └── ProtectedRoute(allowedRoles=["MAINTENANCE_STAFF"]) -> DashboardLayout
        ├── /staff/dashboard
        ├── /staff/issues
        ├── /staff/issues/:issueId
        ├── /staff/issues/:issueId/update
        └── /staff/profile
```

---

## 4. Navigation Flow

```mermaid
flowchart TD
    Landing["Landing Page (/)"] --> Login["Login (/login)"]
    Landing --> Register["Register (/register)"]
    Register --> Login
    Login --> RoleCheck{"Authenticated Role?"}
    RoleCheck -- "STUDENT" --> SDash["Student Dashboard"]
    RoleCheck -- "ADMIN" --> ADash["Admin Dashboard"]
    RoleCheck -- "MAINTENANCE_STAFF" --> MDash["Staff Dashboard"]

    SDash --> Report["Report Issue"]
    SDash --> MyIssues["My Issues"]
    MyIssues --> SDetail["Issue Details"]
    SDetail --> Feedback["Feedback"]
    SDash --> Notif["Notifications"]

    ADash --> AllIssues["All Issues"]
    AllIssues --> IssueMgmt["Issue Management"]
    ADash --> StaffAssign["Staff Assignment"]
    ADash --> Users["User Management"]
    ADash --> Taxonomy["Categories & Locations"]
    ADash --> Analytics["Analytics Dashboard"]

    MDash --> Assigned["Assigned Issues"]
    Assigned --> MDetail["Issue Details"]
    MDetail --> WorkUpdate["Update Work Status"]
```

---

## 5. API Service Organization & State Management

- **`src/services/apiClient.ts`:** Configured Axios instance (`baseURL = import.meta.env.VITE_API_BASE_URL`). Request interceptor attaches `Authorization: Bearer <token>`; response interceptor catches `401` to clear stale session state.
- **Modular Service Files:**
  - `authService.ts` (`login`, `register`, `getCurrentUser`)
  - `issueService.ts` (`listIssues`, `getIssueById`, `createIssue`, `updateIssue`, `deleteIssue`)
  - `assignmentService.ts` (`listAssignments`, `createAssignment`, `updateAssignment`)
  - `taxonomyService.ts` (`listCategories`, `createCategory`, `listLocations`, `createLocation`)
  - `notificationService.ts` (`listNotifications`, `markAsRead`)
  - `feedbackService.ts` (`submitFeedback`, `getIssueFeedback`)
  - `analyticsService.ts` (`getOverview`, `getByCategory`, `getByStatus`, `getResolutionStats`)
- **State Strategy:** React `AuthContext` manages global authentication state (`user`, `token`, `isAuthenticated`, `isLoading`, `login`, `logout`). Screen-level data (tables, charts, forms) uses local component state and custom hooks (`useAuth`, future `usePagination`), avoiding unnecessary global store boilerplate.

---

## 6. Suggested Reusable Components (`src/components/`)

| Component | Responsibility |
| --- | --- |
| `Sidebar.tsx` | Role-aware navigation menu rendered inside `DashboardLayout` |
| `Navbar.tsx` | Top bar with mobile drawer toggle, notification badge link, and user menu |
| `ProtectedRoute.tsx` | Enforces authentication and redirects unauthorized roles to their home portal |
| `StatCard.tsx` | KPI summary card with label, count, and optional icon/trend |
| `StatusBadge.tsx` | Color-coded badge mapping `IssueStatus` and `IssuePriority` enums |
| `DataTable.tsx` | Generic paginated table with empty state and loading skeleton |
| `IssueStatusStepper.tsx` | Visual progress timeline (`SUBMITTED` → `CLOSED`) |
| `Modal.tsx` / `ConfirmDialog.tsx` | Accessible confirmation dialog for assignments, rejections, and deletions |

---

## 7. Textual Screen Wireframes

### 7.1 Dashboard Shell Layout (Student / Admin / Staff)
```text
+-------------------------------------------------------------------------+
| [CampusFix]      Page Title                 [Bell (3)]  [User Name v]   |
+-------------------+-----------------------------------------------------+
| SIDEBAR           |  MAIN WORKSPACE                                     |
|                   |  +------------+ +------------+ +------------+       |
| > Dashboard       |  | Total: 148 | | Active: 55 | | Resolved:85|       |
|   Issues          |  +------------+ +------------+ +------------+       |
|   Assignments     |                                                     |
|   Analytics       |  Filters: [Search...] [Status v] [Priority v]       |
|   Users           |  +-----------------------------------------------+  |
|                   |  | ID          | Title        | Loc  | Status    |  |
|                   |  | CF-2026-042 | Ceiling leak | LH204| IN_PROGR. |  |
|                   |  +-----------------------------------------------+  |
| [Logout]          |  < Page 1 of 8 >                                    |
+-------------------+-----------------------------------------------------+
```

### 7.2 Student "Report New Issue" Screen
```text
+-----------------------------------------------------------------+
| Report a Campus Maintenance Issue                               |
+-----------------------------------------------------------------+
| Issue Title *      : [________________________________________] |
| Category *         : [ Plumbing v ]   Location * : [ ABB-LH204] |
| Detailed Desc. *   : [                                        ] |
|                      [________________________________________] |
| Supporting Images  : [ + Upload JPG/PNG (max 5 MB, up to 5)   ] |
|                      [thumb1.jpg x]                             |
|                                     [ Cancel ]  [ Submit Issue ]|
+-----------------------------------------------------------------+
```

### 7.3 Admin "Issue Management & Staff Assignment" Screen
```text
+-----------------------------------------------------------------+
| CF-2026-0042 : Leaking ceiling pipe in Lecture Hall 204         |
| Status: [ ACKNOWLEDGED ]   Priority: [ HIGH v ]                 |
+------------------------------------+----------------------------+
| Description & Attachments          | Triage & Assignment        |
| Reported by: Aarav Sharma          | Assign Staff:              |
| Location: Academic Block B, LH204  | [ Rohan Verma (Plumbing) v]|
| [Photo Thumbnail]                  | Dispatch Notes:            |
|                                    | [Check valve above row 1 ] |
| Audit Timeline                     | [ Assign Staff ]           |
| - 10:20 Status -> ACKNOWLEDGED     | [ Reject Issue ]           |
+------------------------------------+----------------------------+
```
