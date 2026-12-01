# 07 — Security & Scalability Architecture

## 1. Security Controls

### 1.1 Password Security
- Passwords are never stored or logged in plaintext.
- Uses **Passlib with bcrypt** (`CryptContext(schemes=["bcrypt"], deprecated="auto")`), applying automatic per-user cryptographic salts and configurable work factors.
- Minimum password complexity is enforced on registration/user creation via Pydantic validators (minimum 8 characters, mixed character requirements).

### 1.2 JWT Token Validation
- Access tokens are signed using `HS256` with `JWT_SECRET_KEY` loaded strictly from environment variables (never hardcoded).
- Every token includes standard claims: `sub` (User ObjectId), `role`, `iat` (issued at), and `exp` (expiration).
- `get_current_user` verifies signature, expiration, token type, and active user status in MongoDB before granting access.

### 1.3 Role-Based Access Control (RBAC) & IDOR Prevention
- **Coarse-grained RBAC:** `require_roles(Role.ADMIN, ...)` blocks unauthorized roles at the FastAPI dependency layer (`403 Forbidden`).
- **Fine-grained Ownership (IDOR Prevention):**
  - Endpoints accepting `{issue_id}`, `{user_id}`, or `{notification_id}` verify that `STUDENT` users can only view/mutate their own resources and `MAINTENANCE_STAFF` can only access/update issues explicitly assigned to them.
  - Reporter ID (`reported_by`) and registration role (`STUDENT`) are always derived server-side, never accepted from client payloads.

### 1.4 Input Validation & MongoDB Query Safety
- All path, query, and JSON body inputs are validated by **Pydantic v2** models with explicit string length bounds, enum constraints, and `extra="forbid"` where appropriate.
- **NoSQL Injection Prevention:**
  - PyMongo queries are constructed strictly from typed Python dictionaries (`{"email": validated_email}`)—never passing raw unvalidated request dicts directly into `$where`, `$regex`, or filter clauses.
  - String IDs are validated with `bson.ObjectId.is_valid()` before querying MongoDB, rejecting malformed IDs with `400 Bad Request`.
  - User search strings are escaped with `re.escape()` before constructing regex queries.

### 1.5 File Upload Restrictions
- **Allowed MIME Types & Extensions:** Strictly limited to `image/jpeg` (`.jpg`, `.jpeg`), `image/png` (`.png`), and `image/webp` (`.webp`).
- **Size & Count Caps:** Maximum `5 MB` per file (`MAX_UPLOAD_SIZE_MB`) and maximum `5` attachments per issue.
- **Content Verification:** Validate file magic bytes (header signature) in addition to `Content-Type`, strip original client paths, and store files with generated UUID filenames outside executable/code directories.

### 1.6 CORS, Environment Variables & Sensitive Data Protection
- **CORS:** Configured via `CORS_ORIGINS` environment variable; wildcard `*` with `allow_credentials=True` is prohibited in production.
- **Secrets Management:** `.env` files are excluded via `.gitignore`; repositories contain `.env.example` templates with placeholder values only.
- **Projection & Serialization:** Repository queries explicitly exclude `password_hash` on read projections, and Pydantic response schemas act as an allowlist of serialized fields.
- **Error Handling:** Global exception handlers log full stack traces internally while returning sanitized error envelopes (`code`, `message`) to clients—never leaking database URIs, collection internals, or Python tracebacks.

### 1.7 Audit Logging
- All sensitive mutations (`ISSUE_CREATED`, `STATUS_CHANGED`, `PRIORITY_UPDATED`, `STAFF_ASSIGNED`, `USER_UPDATED`) write an append-only document to `audit_logs` capturing `actor_id`, `actor_role`, `previous_state`, `new_state`, and UTC `created_at`.

---

## 2. Scalability & Performance Considerations

### 2.1 Database Indexing & Query Efficiency
- Compound indexes on `issues` (`{reported_by: 1, created_at: -1}`, `{assigned_to: 1, status: 1}`, `{status: 1, priority: 1, created_at: -1}`) keep dashboard queries performant as ticket volume grows.
- Dedicated collections (`notifications`, `audit_logs`, `assignments`) prevent unbounded growth of `issues` documents.
- Mandatory pagination (`limit <= 100`) prevents memory spikes on list endpoints.

### 2.2 Stateless Horizontal Scaling
- Because FastAPI stores no session state in process memory (JWTs are self-contained and all operational state lives in MongoDB), multiple FastAPI worker processes (`uvicorn --workers N` or Gunicorn + Uvicorn workers) can run behind a reverse proxy/load balancer seamlessly.
- PyMongo's built-in thread-safe connection pool (`MongoClient`) is initialized once at application startup and reused across requests.

### 2.3 Future Scaling Path
- **Object Storage:** Move attachment files from local filesystem to S3-compatible object storage (AWS S3 / MinIO) via a storage service interface without changing the `issues.attachments` schema.
- **Async Notification Dispatch:** Introduce a background task queue (Celery / Redis) if email, SMS, or push notifications are added in later phases.
- **Analytics Caching / Read Replicas:** Route heavy aggregation queries to MongoDB read replicas or cache overview KPIs with short TTLs if campus traffic increases substantially.
