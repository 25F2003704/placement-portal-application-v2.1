# Security Audit Report — Placement Portal Application V2 → V2.1

**Audit Target (Immutable Source):** `placement-portal-application-v2`  
**Remediated Repository:** `placement-portal-application-v2.1`  
**Audit Scope:** Backend (`Flask`, `Flask-JWT-Extended`, `Flask-Caching`, `Flask-Mail`, `Celery`, `SQLAlchemy`), Frontend (`Vue 3`, `Vue Router`, service clients), and project configuration.

---

## Executive Summary

A full security and reliability audit of Placement Portal Application V2 identified **17 actionable findings** across authentication, authorization, Redis response caching, object-level access control (IDOR), file upload handling, secret management, background jobs, and client-side state handling. All findings have been remediated in **V2.1** using minimal, non-breaking changes that preserve existing APIs, workflows, and database models.

---

## Findings by Severity

### Critical

1. **Admin Authorization Bypass & Cache Poisoning on All Admin GET Endpoints**
   - **Location:** `backend/controllers/admin_apis.py` (`/dashboard`, `/companies`, `/students`, `/drives`, `/applications`)
   - **Vulnerability:** `@cache.cached(timeout=300)` was stacked *inside* `@jwt_required()` with no user/role key prefix and ran *before* `admin_required()`.
   - **Impact:** Once an admin populated the cache, any authenticated student or company received the cached 200 OK admin dataset (all students, emails, phone numbers, CGPAs, companies, and applications). Conversely, a non-admin request on a cold cache poisoned the cache with a 403 error for 300 seconds.
   - **Remediation:** Replaced inline checks on cached endpoints with `@admin_only` (runs `verify_jwt_in_request()` and `admin_required()` *before* `@cache.cached(...)`) and added `response_filter=_is_200_response` so only HTTP 200 responses are cached.

2. **Cross-Company IDOR in `close_drive`**
   - **Location:** `backend/controllers/company_apis.py` (`PATCH /api/company/drive/<int:drive_id>/close`)
   - **Vulnerability:** Verified only `company_required()` without verifying `drive.company_id == company.id`.
   - **Impact:** Any authenticated company could close any other company's placement drive by ID.
   - **Remediation:** Added `Company` lookup, `company_found_check(company)`, and ownership check (`drive.company_id != company.id` → HTTP 403).

---

### High

3. **Cross-Student CSV Export Download & Missing Role Check (IDOR)**
   - **Location:** `backend/controllers/student_apis.py` (`GET /api/student/download/<filename>`)
   - **Vulnerability:** Only checked `@jwt_required()`; lacked `student_required()` and filename ownership verification.
   - **Impact:** Any authenticated user could download another student's exported applications CSV (`student_<other_id>_applications_*.csv`).
   - **Remediation:** Enforced `student_required()`, `student_found_check(student)`, `os.path.basename` path check, and `student_{student.id}_` prefix enforcement (HTTP 403 otherwise).

4. **Unauthorized Student Resume Access by Any Company (IDOR)**
   - **Location:** `backend/controllers/company_apis.py` (`GET /api/company/resume/<int:student_id>`)
   - **Vulnerability:** Checked `company_required()` without checking whether the student applied to any drive owned by the requesting company.
   - **Impact:** Any authenticated company could view/download any student's resume PDF.
   - **Remediation:** Added `Application` + `PlacementDrive` join check verifying the student applied to a drive owned by the requesting company (HTTP 403 otherwise).

5. **Hardcoded Secrets, SMTP Credentials, and Default Admin Password**
   - **Location:** `backend/config.py`, `backend/app.py`, `backend/jobs/daily_reminder.py`
   - **Vulnerability:** Hardcoded `SECRET_KEY = "SCRETKEY123"`, `JWT_SECRET_KEY = "secret123"`, `MAIL_USERNAME`, `MAIL_PASSWORD`, default admin (`admin@gmail.com` / `"a1"`), and `TEST_EMAIL`.
   - **Impact:** Forged JWT tokens (including admin impersonation), compromised SMTP credentials, and predictable default admin access.
   - **Remediation:** Migrated all secrets and sensitive configuration to `os.getenv(...)` with `python-dotenv` support, added `.env.example`, made admin seeding conditional on `ADMIN_EMAIL` & `ADMIN_PASSWORD`, and documented setup in `README.md`.

6. **Resume Filename Injection & Exception/Crash Vulnerabilities in Authentication APIs**
   - **Location:** `backend/controllers/authentication_apis.py` (`/login`, `/student/register`, `/company/register`)
   - **Vulnerability:** `student_register` accepted `resume` from user JSON (allowing reference injection to another student's file in `uploads/`); missing JSON/null passwords caused 500 crashes or empty passwords; `except Exception as e` returned `str(e)` leaking SQLite/SQLAlchemy errors.
   - **Remediation:** Forced `resume=None` on registration, added `request.get_json(silent=True)` and required-field validation, and returned generic registration failure messages.

7. **Closed Drive Application Bypass & Missing Blacklist Enforcement**
   - **Location:** `backend/controllers/student_apis.py` (`POST /api/student/apply`)
   - **Vulnerability:** Checked `drive.status == "Approved"` and `drive.company.is_blacklisted`, but never checked `drive.drive_status != "Open"` or `student.is_blacklisted`.
   - **Remediation:** Enforced `drive.drive_status == "Open"`, `not student.is_blacklisted`, and `drive_id` input validation.

8. **Unvalidated Resume File Content & Missing Upload Size Limit**
   - **Location:** `backend/controllers/student_apis.py` (`POST /api/student/upload_resume`), `backend/app.py`
   - **Vulnerability:** Checked only `.endswith(".pdf")` with no file header check and no Flask `MAX_CONTENT_LENGTH`.
   - **Remediation:** Added PDF magic-byte validation (`b"%PDF-"`) and `MAX_CONTENT_LENGTH` (default 5 MB via `MAX_UPLOAD_SIZE_BYTES`).

9. **Unconditional `debug=True` in Flask Entrypoint**
   - **Location:** `backend/app.py`
   - **Vulnerability:** `app.run(debug=True)` was hardcoded, exposing the Werkzeug interactive debugger if run outside local dev.
   - **Remediation:** Controlled via `FLASK_DEBUG` environment variable (defaults to `False`).

---

### Medium

10. **Cache Poisoning via Error Caching on Company & Student Endpoints**
    - **Location:** `backend/controllers/company_apis.py`, `backend/controllers/student_apis.py`
    - **Remediation:** Added `@company_only` / `@student_only` above `@cache.cached(...)` and `response_filter=_is_200_response`.

11. **Wildcard CORS With `supports_credentials=True`**
    - **Location:** `backend/app.py`
    - **Remediation:** Restricted `CORS` `origins` using `CORS_ORIGINS` (defaulting to `http://localhost:5173,http://127.0.0.1:5173`).

12. **Missing Null/Role Checks in `edit_drive`, `export_csv`, `export_status`, `admin_dashboard`, and `monthly_report`**
    - **Location:** `backend/controllers/company_apis.py`, `backend/controllers/student_apis.py`, `backend/controllers/admin_apis.py`, `backend/jobs/monthly_report.py`
    - **Remediation:** Added `company_found_check`, `student_found_check`, `student_required()`, and `admin is None` guards.

13. **Daily Reminder Job Sent Reminders for Expired Drives**
    - **Location:** `backend/jobs/daily_reminder.py`
    - **Remediation:** Added `deadline_date < date.today()` check to skip expired drives.

14. **Infinite Polling Loop on CSV Export Failure in Frontend**
    - **Location:** `frontend/src/views/StudentDashboard.vue`, `frontend/src/services/student.js`
    - **Remediation:** Handled missing `task_id`, `FAILURE` state, and network errors with `clearInterval` and error alerts; checked `response.ok` in `downloadCSV`.

---

### Low

15. **Missing Client-Side Route Auth/Role Guard & Filename Case Mismatch**
    - **Location:** `frontend/src/router/index.js`, `frontend/src/views/LoginView.Vue` → `LoginView.vue`
    - **Remediation:** Added `router.beforeEach` token/role redirect guard and normalized `LoginView.vue` casing for case-sensitive filesystems.

16. **Case-Sensitive Branch Comparison in Student Drive Eligibility**
    - **Location:** `backend/controllers/student_apis.py`
    - **Remediation:** Normalized `.strip().lower()` matching on `eligible_branch` and `student.branch`.

17. **Dead Code, Unused Imports, Incomplete `.gitignore`, and Incomplete `README.md`**
    - **Location:** `backend/celery_config.py`, `backend/jobs/daily_reminder.py`, `backend/jobs/export_csv.py`, `backend/models.py`, `.gitignore`, `README.md`
    - **Remediation:** Removed commented-out duplicate tasks and unused imports; updated `.gitignore` for `.env.*`, `*.db`, `*.sqlite*`, `celerybeat-schedule*`, and key/cert files; updated `README.md` with setup and environment instructions.

---

## Verification

- All backend Python modules pass `python -m py_compile`.
- Automated Flask `test_client()` verification confirmed all security checks (`ALL_SECURITY_TESTS_PASSED`):
  - Admin cache poisoning & non-admin access returns HTTP 403 even after admin cache warm-up, and cold-cache non-admin requests do not block subsequent admin requests.
  - Registration `resume` payload injection is ignored (`Student.resume` remains `None`).
  - Cross-company `close_drive` and `view_resume` IDOR attempts return HTTP 403.
  - Non-PDF uploads with `.pdf` extension return HTTP 400.
  - Cross-student `download_csv` IDOR attempts return HTTP 403.
  - Applying to a closed drive returns HTTP 400.
- All frontend JavaScript modules pass `node --check`, and all Vue single-file component `<template>` tags are verified balanced.
