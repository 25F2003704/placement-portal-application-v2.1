# Architecture Changes — V2 → V2.1

Placement Portal Application V2.1 preserves the existing Flask + SQLAlchemy + Redis/Celery + Vue 3 architecture, API endpoints, and database schema of V2 while introducing targeted cross-cutting hardening and UI consistency improvements.

---

## 1. Pre-Cache Authorization Decorator Pipeline

### Before (V2)
- Routes stacked `@jwt_required()` above `@cache.cached(...)` and performed role validation (`admin_required()`, `company_required()`, `student_required()`) *inside* the view function.
- `Flask-Caching` executed before role checks and cached responses regardless of HTTP status code. For `admin_apis.py` (which also omitted a user/role `key_prefix`), this caused cross-role data leakage and 403 cache poisoning.

### After (V2.1)
- Introduced role-enforcing route decorators (`@admin_only` in `backend/controllers/admin_apis.py`, `@company_only` in `backend/controllers/company_apis.py`, `@student_only` in `backend/controllers/student_apis.py`) wrapping `@cache.cached(...)`.
- Every cached route now runs `verify_jwt_in_request()` and role verification **before** cache lookup.
- Added `_is_200_response` as `response_filter` on `@cache.cached(...)` so non-200 error responses are never stored in Redis.

```text
Request ─▶ @<role>_only (JWT + Role Check) ─▶ @cache.cached (response_filter=200) ─▶ Route Handler
                 │ fail (401/403)
                 ▼
          Immediate Error (Bypass Cache)
```

---

## 2. Object-Level Ownership Enforcement (IDOR Protection)

- **Drive Closing (`company_apis.py`):** `PATCH /api/company/drive/<drive_id>/close` now resolves the authenticated `Company` and verifies `drive.company_id == company.id`.
- **Resume Viewing (`company_apis.py`):** `GET /api/company/resume/<student_id>` now verifies an `Application` links the target `Student` to a `PlacementDrive` owned by the authenticated `Company`.
- **CSV Download (`student_apis.py`):** `GET /api/student/download/<filename>` now requires the `student` role and verifies both path normalization (`os.path.basename`) and ownership prefix (`student_{student.id}_`).

---

## 3. Environment-Driven Configuration & Startup Hardening

- **Centralized `.env` Loading (`backend/config.py`):** Added `python-dotenv` loading (with safe `ImportError` fallback) and moved `SECRET_KEY`, `JWT_SECRET_KEY`, and `SQLALCHEMY_DATABASE_URI` to `os.getenv(...)`.
- **Application & Celery Settings (`backend/app.py`, `backend/jobs/daily_reminder.py`):** Replaced hardcoded Redis/Celery URLs, Gmail SMTP credentials, admin seeding credentials, `TEST_MODE`/`TEST_EMAIL`, `FLASK_DEBUG`, `CORS_ORIGINS`, and `MAX_UPLOAD_SIZE_BYTES` with `os.getenv(...)`.
- **Optional Admin Seeding:** `backend/app.py` always runs `db.create_all()` on startup, and only seeds an initial admin account when both `ADMIN_EMAIL` and `ADMIN_PASSWORD` are configured.

---

## 4. Upload & Input Validation Hardening

- **PDF Magic-Byte Check + Size Cap:** `POST /api/student/upload_resume` verifies the `%PDF-` signature alongside `.pdf` extension checks, bounded by Flask `MAX_CONTENT_LENGTH`.
- **Registration & State Validation:** `authentication_apis.py` ignores client-supplied `resume` fields during registration, validates required inputs before hashing/DB writes, and masks internal exceptions. `student_apis.py` enforces `drive_status == "Open"` and `not student.is_blacklisted` on drive applications.

---

## 5. Frontend Architecture & UX Modernization

- **Shared Design System (`frontend/src/assets/portal.css`):** Introduced centralized CSS variables, typography, card elevation, badge pills, navbar styles, and table styles imported in `frontend/src/main.js`.
- **Route Protection (`frontend/src/router/index.js`):** Added `router.beforeEach` metadata guards (`requiresAuth`, `role`) redirecting unauthenticated or mismatched-role navigation.
- **Cross-Platform Case Fix:** Renamed `LoginView.Vue` to `LoginView.vue` to match the router import on case-sensitive filesystems.
- **Resilient Async Polling (`StudentDashboard.vue`, `student.js`):** Guarded CSV export polling against missing `task_id`, `FAILURE` status, and network exceptions, and checked `response.ok` on CSV downloads.
