# V2 to V2.1 Migration Report

This document summarizes the security vulnerabilities, backend/frontend bugs, and UI modernization updates implemented in **Placement Portal Application V2.1** derived from **Placement Portal Application V2**.

---

## 1. Major Vulnerabilities & Bugs Found

| # | Vulnerability / Issue | Severity | Root Cause | Fix Implemented | Files Changed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Admin authorization bypass & cache poisoning | **Critical** | `@cache.cached(timeout=300)` ran inside `@jwt_required()` with no role check before cache lookup and no user/role cache key prefix | Added `@admin_only` decorator before `@cache.cached` and `response_filter=_is_200_response` | `backend/controllers/admin_apis.py` |
| 2 | Company `close_drive` IDOR | **Critical** | `PATCH /api/company/drive/<drive_id>/close` never checked `drive.company_id == company.id` | Loaded authenticated `Company` and enforced `drive.company_id == company.id` (403 on mismatch) | `backend/controllers/company_apis.py` |
| 3 | Student CSV export download IDOR | **High** | `GET /api/student/download/<filename>` lacked `student_required()` and filename ownership validation | Enforced `student_required()`, `os.path.basename`, and `student_{student.id}_` prefix check | `backend/controllers/student_apis.py` |
| 4 | Company resume download IDOR | **High** | `GET /api/company/resume/<student_id>` allowed any company to download any student's resume | Verified an `Application` joins the student to a `PlacementDrive` owned by the company | `backend/controllers/company_apis.py` |
| 5 | Hardcoded secrets, SMTP credentials & admin password | **High** | `SECRET_KEY`, `JWT_SECRET_KEY`, `MAIL_*`, `admin@gmail.com`/`a1`, and `TEST_EMAIL` stored in source | Migrated all secrets to `os.getenv(...)` + `python-dotenv`; added `.env.example` & updated `README.md` | `backend/config.py`, `backend/app.py`, `backend/jobs/daily_reminder.py`, `backend/requirements.txt`, `.env.example`, `README.md` |
| 6 | Auth registration `resume` injection, crashes & DB error leaks | **High** | `student_register` accepted `resume` from JSON; missing fields/JSON crashed; `str(e)` leaked SQLite errors | Forced `resume=None`, added silent JSON + required field validation, masked 500 error details | `backend/controllers/authentication_apis.py` |
| 7 | Closed drive & blacklisted student application bypass | **High** | `apply_drive` omitted `drive.drive_status == "Open"` and `student.is_blacklisted` checks | Added `drive_status != "Open"`, `student.is_blacklisted`, and `drive_id` presence checks | `backend/controllers/student_apis.py` |
| 8 | Unvalidated PDF upload content & missing size cap | **High** | `upload_resume` checked only `.endswith(".pdf")`; no Flask `MAX_CONTENT_LENGTH` | Added `%PDF-` magic-byte check and `MAX_CONTENT_LENGTH` (default 5 MB) | `backend/controllers/student_apis.py`, `backend/app.py` |
| 9 | Hardcoded Flask `debug=True` | **High** | `app.run(debug=True)` always enabled Werkzeug debugger | Controlled via `FLASK_DEBUG` env var (defaults to `False`) | `backend/app.py` |
| 10 | Company & student route cache error poisoning | **Medium** | `@cache.cached` ran before role check and cached 403/404 responses | Added `@company_only` / `@student_only` above `@cache.cached` with `response_filter=_is_200_response` | `backend/controllers/company_apis.py`, `backend/controllers/student_apis.py` |
| 11 | Wildcard CORS with credentials | **Medium** | `CORS(app, supports_credentials=True)` allowed arbitrary origins | Restricted `origins` via `CORS_ORIGINS` env var | `backend/app.py` |
| 12 | Missing null/role/status guards | **Medium** | Missing `None` checks in `edit_drive`, `export_csv`, `admin_dashboard`, `monthly_report`; unvalidated status in `update_application_status`; missing role check in `export_status` | Added `company_found_check`, `student_found_check`, `admin is None` guard, `student_required()`, and status allowlist | `backend/controllers/company_apis.py`, `backend/controllers/student_apis.py`, `backend/controllers/admin_apis.py`, `backend/jobs/monthly_report.py` |
| 13 | Daily reminder emails for expired drives | **Medium** | `daily_reminder.py` only checked `deadline_date > target_date` | Added `deadline_date < date.today()` filter | `backend/jobs/daily_reminder.py` |
| 14 | Infinite CSV export polling & blob leak on frontend | **Medium** | `StudentDashboard.vue` never cleared `setInterval` on failure; `downloadCSV` ignored `!response.ok`; `viewResume` never revoked blob URLs | Added error/failure interval cleanup, `response.ok` guard, and `URL.revokeObjectURL` cleanup | `frontend/src/views/StudentDashboard.vue`, `frontend/src/services/student.js`, `frontend/src/services/admin.js`, `frontend/src/services/company.js` |
| 15 | Missing route guard & filename casing bug | **Low** | No `router.beforeEach` guard; `LoginView.Vue` mismatched `LoginView.vue` import | Added role/token route guard and renamed `LoginView.Vue` → `LoginView.vue` | `frontend/src/router/index.js`, `frontend/src/views/LoginView.vue` |
| 16 | Case-sensitive branch matching in student drives | **Low** | Exact `==` failed when student branch casing differed from drive criteria | Normalized `.strip().lower()` comparison | `backend/controllers/student_apis.py` |
| 17 | Dead code, incomplete `.gitignore`, & outdated `README.md` | **Low** | Commented-out duplicate tasks, unused imports, missing `.db`/`celerybeat-schedule*`/`.env.*` ignores, wrong `requirements.txt` path | Removed dead code/imports, updated `.gitignore`, updated `README.md` | `backend/celery_config.py`, `backend/jobs/daily_reminder.py`, `backend/jobs/export_csv.py`, `backend/models.py`, `.gitignore`, `README.md` |

---

## 2. Architecture & UI Improvements

- **Pre-Cache Role Enforcement:** Authorization now executes cleanly before Redis cache lookups across admin, company, and student GET endpoints, and non-200 responses are excluded from caching.
- **Environment-First Configuration:** `.env.example` and `python-dotenv` standardize local and production configuration without committing credentials.
- **Modernized Frontend UI:** Added `frontend/src/assets/portal.css` and refined `LoginView.vue`, `StudentRegisterView.vue`, `CompanyRegisterView.vue`, `AdminDashboard.vue`, `CompanyDashboard.vue`, and `StudentDashboard.vue` with consistent typography, stat cards, responsive grids, polished tables, and status badges while keeping all existing workflows unchanged.

---

## 3. Commit History (V2.1)

1. `chore: import placement-portal-application-v2 baseline into v2.1`
2. `Fix admin authorization bypass`
3. `Fix cache poisoning vulnerabilities`
4. `Fix student and company IDOR and authorization issues`
5. `Improve upload security and input validation`
6. `Refactor configuration and environment handling`
7. `Frontend modernization`
8. Documentation (`SECURITY_AUDIT_REPORT.md`, `ARCHITECTURE_CHANGES.md`, `V2_TO_V2.1_MIGRATION_REPORT.md`)
