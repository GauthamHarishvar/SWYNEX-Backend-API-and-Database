# 01 — Project Overview

## 1. Executive Summary

**CampusFix** (Smart Campus Issue Reporting and Resolution Platform) is a centralized, role-based web application designed to streamline campus facility maintenance within a college or university environment. It bridges the communication gap between **Students** who encounter infrastructure or facility issues, **Administrators** who triage and oversee campus operations, and **Maintenance Staff** who execute physical repairs.

This project is developed as **Task 1: Project Architecture** under the Full Stack Development Internship at **SWYNEX Technologies**.

---

## 2. Problem Statement

Traditional campus maintenance reporting relies on fragmented channels—verbal complaints to hostel wardens, scattered emails to facility offices, paper logbooks, or informal messaging groups. This causes five recurring operational failures:

1. **Scattered Reporting Channels:** Students lack a single, standardized portal to report electrical, plumbing, IT, furniture, or sanitation issues.
2. **Lack of Central Visibility:** Administrators cannot easily view campus-wide issue volume, identify recurring problem buildings, or balance technician workloads.
3. **Unstructured Work Dispatch:** Maintenance staff frequently receive vague instructions without precise location tags, priority levels, or photographic evidence.
4. **Opaque Resolution Progress:** Students rarely receive updates after reporting a problem, leading to duplicate complaints and frustration.
5. **Absence of Historical & Audit Records:** Without structured persistence, the campus has no historical baseline for resolution times, staff accountability, or student satisfaction.

---

## 3. Proposed Solution & Objectives

CampusFix introduces a deterministic, transparent maintenance workflow backed by a single source of truth in MongoDB:

- **Centralized Intake:** A structured form capturing category, campus location, description, and supporting images, generating a unique human-readable tracking number (`CF-YYYY-NNNN`).
- **Role-Based Access Control (RBAC):** Distinct portals and API authorization rules for `STUDENT`, `ADMIN`, and `MAINTENANCE_STAFF`.
- **Enforced Issue Lifecycle:** Strict status transitions (`SUBMITTED → ACKNOWLEDGED → ASSIGNED → IN_PROGRESS → RESOLVED → CLOSED`, plus `REJECTED`) preventing unauthorized or out-of-order state mutations.
- **Accountability & History:** Automatic creation of `assignments`, `notifications`, and immutable `audit_logs` on every workflow action.
- **Data-Driven Oversight:** Aggregated dashboard analytics by status, category, location, and average resolution time.

---

## 4. Scope & Boundaries

### In Scope (Architecture & Starter Repository)
- Conventional full-stack web architecture (React + TypeScript frontend, FastAPI + Python backend, MongoDB database).
- Stateless JWT authentication and RBAC authorization.
- In-app notification persistence using a MongoDB `notifications` collection.
- Local/configured attachment metadata and upload validation rules.
- Comprehensive system, database, REST API, frontend, workflow, and security documentation.
- Runnable starter backend and buildable starter frontend with clearly identified placeholder modules.

### Out of Scope
- **No AI / Machine Learning:** CampusFix does **not** use LLMs, chatbots, automated image classification, or predictive ML models. All categorization, triage, and assignment decisions are performed explicitly by users through deterministic workflows.
- **No External Messaging Gateways in v1:** SMS, WhatsApp, and SMTP email gateways are deferred to future phases; v1 uses in-app notifications.
- **No Full Production CRUD in Task 1:** Task 1 establishes the verified architecture, contracts, and runnable starter skeleton; full module implementations follow in subsequent tasks.

---

## 5. User Roles & Capabilities

| Capability | Student (`STUDENT`) | Administrator (`ADMIN`) | Maintenance Staff (`MAINTENANCE_STAFF`) |
| --- | :---: | :---: | :---: |
| Register & Log In | Yes | Managed / Seeded | Managed / Seeded |
| Submit New Issue & Upload Images | Yes | No (Triage Role) | No (Execution Role) |
| View Own Submitted Issues | Yes | N/A | N/A |
| View Assigned Issues Only | N/A | N/A | Yes |
| View All Campus Issues & Filter | No | Yes | No |
| Acknowledge / Reject Issues | No | Yes | No |
| Set / Update Issue Priority | No | Yes | No |
| Assign / Reassign Maintenance Staff | No | Yes | No |
| Update Work Progress (`IN_PROGRESS`, `RESOLVED`) | No | Yes (Override/Close) | Yes (Assigned Issues Only) |
| Close Resolved Issue (`CLOSED`) | Yes (Own Issue) | Yes | No |
| Add Resolution Notes | No | Optional | Yes (Required on Resolve) |
| Submit Post-Resolution Feedback | Yes (Own Resolved/Closed Issue) | No | No |
| Manage Users, Categories & Locations | No | Yes | No |
| View Campus Analytics & Audit Logs | No | Yes | No |
| Receive & Read In-App Notifications | Yes (Own) | Yes (Own) | Yes (Own) |

---

## 6. Core Application Modules

1. **Authentication & Authorization (`auth`, `users`):** Registration (restricted to `STUDENT` self-registration; staff/admin accounts provisioned by `ADMIN`), bcrypt password hashing, JWT issuance, and RBAC route guards.
2. **Issue Reporting (`issues`, `categories`, `locations`):** Structured issue creation with validated category/location references, attachment metadata, and sequential `issue_number` generation.
3. **Issue Management & Dispatch (`issues`, `assignments`):** Search, multi-criteria filtering, priority assignment (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`), and staff dispatch tracking.
4. **Workflow & Status Tracking (`issues`, `audit_logs`):** Deterministic state machine enforcement with audit trail logging.
5. **In-App Notifications (`notifications`):** Event-driven notification records created on new submissions (to admins), assignments (to staff), and status changes (to students).
6. **Dashboard & Analytics (`analytics`):** Role-specific summary KPIs and Recharts visualizations for administrators.
7. **Feedback & Audit History (`feedback`, `audit_logs`):** Student satisfaction ratings/comments after resolution and immutable administrative audit records.

---

## 7. Technology Stack Selection

| Component | Chosen Technology | Architectural Rationale |
| --- | --- | --- |
| **Frontend UI** | React 18 + TypeScript + Vite | Strong static typing aligned with backend schemas, fast HMR build pipeline, modular component ecosystem |
| **Styling** | Tailwind CSS | Utility-first consistency for clean SaaS dashboard layouts, responsive grids, and status badges |
| **Routing & HTTP** | React Router + Axios | Declarative role-protected routes; Axios interceptors simplify JWT attachment and 401 handling |
| **Charts** | Recharts | Native React SVG charting well suited for bar, pie/donut, and trend visualizations |
| **Backend API** | Python + FastAPI | High-performance async/sync routing, native Pydantic validation, automatic OpenAPI/Swagger generation |
| **Data Validation** | Pydantic v2 | Strict schema contracts, custom validators, clean separation between DB documents and API DTOs |
| **Database Driver** | PyMongo | Official, lightweight synchronous MongoDB driver offering direct control over queries, projections, and indexes |
| **Database** | MongoDB | Flexible document model suitable for issue metadata, attachment arrays, and schema-extensible audit logs |
| **Auth & Security** | PyJWT / python-jose + Passlib (bcrypt) | Industry-standard stateless bearer tokens and salted adaptive password hashing |
