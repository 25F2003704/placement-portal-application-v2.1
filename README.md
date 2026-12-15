<div align="center">

# SkillBridge — Placement Portal Application v2.1

**A security-hardened, UI-modernized full-stack campus placement management platform.**  
Built for **Students**, **Recruiting Companies**, and **Placement Cell Admins** with real-time workflows, asynchronous background jobs, Redis caching, and a refined Light / Ayu Mirage Dark interface.

<p align="center">
  <img src="https://img.shields.io/badge/Vue.js-3.5-4FC08D?style=flat-square&labelColor=1F2430&logo=vuedotjs&logoColor=4FC08D" alt="Vue 3.5" />&nbsp;
  <img src="https://img.shields.io/badge/Vite-8.1-646CFF?style=flat-square&labelColor=1F2430&logo=vite&logoColor=646CFF" alt="Vite" />&nbsp;
  <img src="https://img.shields.io/badge/Flask-3.1-FFFFFF?style=flat-square&labelColor=1F2430&logo=flask&logoColor=FFFFFF" alt="Flask 3.1" />&nbsp;
  <img src="https://img.shields.io/badge/SQLAlchemy-SQLite-3B82F6?style=flat-square&labelColor=1F2430&logo=sqlite&logoColor=3B82F6" alt="SQLAlchemy" />&nbsp;
  <img src="https://img.shields.io/badge/Redis-Cache-DC382D?style=flat-square&labelColor=1F2430&logo=redis&logoColor=DC382D" alt="Redis" />&nbsp;
  <img src="https://img.shields.io/badge/Celery-5.6-37814A?style=flat-square&labelColor=1F2430&logo=celery&logoColor=37814A" alt="Celery" />&nbsp;
  <img src="https://img.shields.io/badge/JWT-Auth-EA8253?style=flat-square&labelColor=1F2430&logo=jsonwebtokens&logoColor=EA8253" alt="JWT Auth" />
</p>

<p>
  <a href="#-features-by-role">Features</a> •
  <a href="#-system-architecture">Architecture</a> •
  <a href="#-ui--experience-highlights">UI Highlights</a> •
  <a href="#-project-structure">Structure</a> •
  <a href="#-installation--setup">Setup</a> •
  <a href="#-running-the-application">Run</a> •
  <a href="#-documentation--reports">Docs</a>
</p>

</div>

---

[<div align="center">
  <video src="brag-output-v4/brag.mp4" poster="brag-output-v4/cover.jpg" controls playsinline preload="metadata" width="860"></video>
  <br />
  <sub>52s walkthrough · Student, Company &amp; Admin portals + Ayu Mirage Dark Mode</sub>
</div>](https://github.com/user-attachments/assets/522d93b1-5e77-4452-9aed-7e9fcd76c2b4
)

---

## Overview

**SkillBridge (MAD-II Placement Portal v2.1)** is a full-stack campus recruitment platform evolved from v2.0 with hardened JWT authentication, strict file-upload validation, Redis-backed API caching with automatic invalidation, Celery background task processing, and a completely redesigned Vue 3 Single-Page Application.

Whether you are a **student** discovering eligible drives and tracking interview stages, a **company recruiter** screening applicants and scheduling interviews, or a **placement administrator** governing company approvals and placement analytics, every workflow lives in one cohesive workspace.

---

## ✨ Features by Role

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🎓 Student Portal</h3>
      <ul>
        <li><strong>Overview & KPIs:</strong> Live application stats, stage breakdown donut, featured drives, and recent activity.</li>
        <li><strong>Browse Companies & Drives:</strong> Instant eligibility checks (branch, CGPA), company details modal, and 1-click drive applications.</li>
        <li><strong>My Applications:</strong> Track status across <em>Applied → Shortlisted → Interview Scheduled → Selected / Rejected</em>.</li>
        <li><strong>Profile & Resume:</strong> Edit academic details, crop profile photo (<code>AvatarCropModal</code>), and upload/verify PDF resumes.</li>
        <li><strong>Notifications Drawer:</strong> Real-time alerts for selection updates, interviews, and newly opened eligible drives.</li>
        <li><strong>Celebration & Export:</strong> Interactive shortlist/selection celebration modal and async Celery CSV export.</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h3>🏢 Company Portal</h3>
      <ul>
        <li><strong>Recruiter Workspace:</strong> Manage company profile, approval status, and recruitment overview KPIs.</li>
        <li><strong>Placement Drives:</strong> Create, edit, and manage drives with role, CTC package, eligibility criteria, and deadlines.</li>
        <li><strong>Applicant Screening:</strong> Inspect candidate profiles, GPAs, and inline PDF resumes via <code>StudentDetailsModal</code>.</li>
        <li><strong>Hiring Pipeline:</strong> Shortlist, schedule interviews (date/time/Meet link), select, or reject candidates with instant status updates.</li>
        <li><strong>Recruiter Remarks:</strong> Internal notes and structured interview feedback workflows.</li>
        <li><strong>Drive Analytics:</strong> Track total applicants and stage conversion per drive.</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h3>🛡️ Admin Cell</h3>
      <ul>
        <li><strong>Placement Command:</strong> System-wide metrics across students, companies, drives, and placement conversion rates.</li>
        <li><strong>Company Governance:</strong> Approve, reject, or blacklist/unblacklist recruiting organizations.</li>
        <li><strong>Drive Approvals:</strong> Review and approve/reject pending placement drives before they go live to students.</li>
        <li><strong>Student & Application Oversight:</strong> Search, filter, and manage student records and placement activity.</li>
        <li><strong>Activity & Audit Oversight:</strong> Monitor approvals, rejections, and recent platform actions.</li>
        <li><strong>Summary Export:</strong> One-click placement summary CSV export.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🎨 UI & Experience Highlights

- **Ayu Mirage Dark Mode & Light Mode:** Powered by `LiquidGlassToggle.vue` with a radial View-Transition wave emerging from the toggle button, preserving glassmorphism blur and subtle doodle backgrounds across all three dashboards.
- **Unified Bento Workspace:** Built with `DashboardShell.vue`, `StatCard.vue`, `CompanyOrganicCard.vue`, and `EmergingDialog.vue` for consistent spacing, depth, and smooth spring transitions.
- **Quick Search (`Ctrl + K`):** Global `SearchAutocomplete.vue` to jump between companies, drives, students, and applications.
- **Interactive Campus Assistant:** Built-in `PixelChatbot.vue` assistant for quick portal guidance.
- **Account Security UX:** In-app `ChangePasswordModal.vue`, forgot-password recovery flow, and `PasswordStrengthMeter.vue`.

---

## 🧱 System Architecture

```mermaid
flowchart LR
    Client["Vue 3 SPA (:5173)<br/>Pinia · Vue Router · Axios"] -->|JWT Bearer REST API| API["Flask API Server (:5000)<br/>SQLAlchemy · Flask-JWT-Extended"]
    API <-->|Read / Write| DB[("SQLite Database<br/>placement_portal.db")]
    API <-->|Cache & Invalidate| Redis[("Redis (:6379)<br/>API Cache & Broker")]
    Redis <-->|Task Queue| Worker["Celery Worker<br/>CSV Export · Async Emails"]
    Beat["Celery Beat Scheduler"] -->|Daily Reminders &<br/>Monthly Reports| Redis
    Worker -->|TLS SMTP| Mail["Gmail / SMTP Server"]
```

### Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | Vue `3.5`, Vue Router `5.2`, Pinia `4.0`, Vite `8.1`, Bootstrap `5.3`, Axios, Lucide Icons |
| **Backend** | Python, Flask `3.1`, Flask-SQLAlchemy `3.1`, Flask-JWT-Extended `4.7`, Flask-CORS `6.0`, Flask-Mail `0.10` |
| **Database** | SQLite (`instance/placement_portal.db`) |
| **Caching & Queue** | Redis (`redis==4.6.0`, `Flask-Caching`), Celery `5.6` + Celery Beat |
| **Email & Reporting** | Gmail SMTP, Jinja2 HTML reports, Matplotlib |

---

## 📁 Project Structure

```text
placement-portal-application-v2.1/
├── backend/
│   ├── controllers/
│   │   ├── admin_apis.py            # Admin governance, approvals & metrics
│   │   ├── authentication_apis.py   # Login, registration & JWT auth routes
│   │   ├── company_apis.py          # Drives, applicant screening & status updates
│   │   └── student_apis.py          # Profile, resume upload, apply & CSV export
│   ├── jobs/
│   │   ├── daily_reminder.py        # Scheduled daily drive reminder task
│   │   ├── export_csv.py            # Asynchronous Celery CSV export job
│   │   └── monthly_report.py        # Monthly HTML/email placement summary job
│   ├── services/                    # Email & helper services
│   ├── uploads/                     # Validated student PDF resumes & avatars
│   ├── app.py                       # Flask + Celery entry point
│   ├── config.py                    # Environment-driven app configuration
│   ├── cache_config.py              # Redis Flask-Caching setup
│   ├── celery_config.py             # Celery broker & Beat schedule
│   ├── database.py                  # DB initialization & admin seeding
│   ├── models.py                    # User, Student, Company, Drive, Application
│   └── requirements.txt             # Python dependencies
├── frontend/
│   └── src/
│       ├── assets/                  # Portal CSS, themes & doodle textures
│       ├── components/
│       │   ├── modals/              # Role-specific modals (student, company, admin)
│       │   └── ui/                  # Reusable UI system (LiquidGlassToggle, StatCard, etc.)
│       ├── router/                  # Role-guarded Vue Router configuration
│       ├── services/                # Axios API client & auth interceptors
│       ├── stores/                  # Pinia state management
│       └── views/                   # HeroView, Auth views & 3 Role Dashboards
├── .env.example                     # Sample environment configuration
├── start.bat                        # Windows one-click launcher (Redis + Flask + Celery + Vite)
├── stop.bat                         # Windows service shutdown script
├── ARCHITECTURE_CHANGES.md          # v2 → v2.1 architectural changelog
├── SECURITY_AUDIT_REPORT.md         # Security hardening & vulnerability audit
├── V2_TO_V2.1_MIGRATION_REPORT.md   # Full migration summary
└── BACKEND_IMPLEMENTATION_GUIDE.pdf # Extended backend feature specification
```

---

## ⚙️ Installation & Setup

### Prerequisites
- **Python 3.10+**
- **Node.js 22.18+** (or `>=24.12.0`) & **npm**
- **Redis Server** running on `localhost:6379` (required for API caching and Celery)

### 1. Clone & Install Dependencies

```bash
# Backend dependencies
cd backend
pip install -r requirements.txt

# Frontend dependencies
cd ../frontend
npm install
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` in the repository root and replace the placeholder values (**never commit `.env`**):

```bash
cp .env.example .env
```

<details>
<summary><strong>View Environment Variables Reference</strong></summary>

| Variable | Default / Example | Description |
| :--- | :--- | :--- |
| `SECRET_KEY` | *(required)* | Strong random secret key for Flask sessions & signing |
| `JWT_SECRET_KEY` | *(required)* | Strong random secret key for `Flask-JWT-Extended` |
| `SQLALCHEMY_DATABASE_URI` | `sqlite:///placement_portal.db` | SQLAlchemy database connection URI |
| `CORS_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Comma-separated allowed frontend origins |
| `MAX_UPLOAD_SIZE_BYTES` | `5242880` | Max resume/upload size in bytes (5 MB default) |
| `FLASK_DEBUG` | `False` | Toggle Flask debug mode |
| `CELERY_BROKER_URL` | `redis://localhost:6379/0` | Redis broker URL for Celery |
| `CELERY_RESULT_BACKEND` | `redis://localhost:6379/0` | Redis result backend for Celery |
| `CACHE_REDIS_HOST` | `localhost` | Redis host for Flask-Caching |
| `CACHE_REDIS_PORT` | `6379` | Redis port for Flask-Caching |
| `MAIL_SERVER` / `MAIL_PORT` | `smtp.gmail.com` / `587` | SMTP server and port (`MAIL_USE_TLS=True`) |
| `MAIL_USERNAME` / `MAIL_PASSWORD` | — | SMTP credentials / App Password |
| `MAIL_DEFAULT_SENDER` | — | Default sender address for automated emails |
| `ADMIN_EMAIL` / `ADMIN_PASSWORD` | — | Seeds the initial Admin account on startup when both are set |
| `TEST_MODE` / `TEST_EMAIL` | `False` | Optional recipient override for testing daily reminder jobs |

> `python-dotenv` is included in `backend/requirements.txt`, so `.env` is loaded automatically on startup.

</details>

---

## 🚀 Running the Application

### Option A: Windows One-Click Launcher

Ensure the **Redis** Windows service is running, then run from the project root:

```cmd
start.bat
```

To stop all launched services cleanly:

```cmd
stop.bat
```

### Option B: Manual Startup (4 Terminals)

Make sure Redis is running on `localhost:6379`, then start each service:

```bash
# Terminal 1 — Flask Backend (:5000)
cd backend
python app.py

# Terminal 2 — Celery Worker (Async CSV exports & emails)
cd backend
celery -A app:celery worker --pool=solo --loglevel=info

# Terminal 3 — Celery Beat (Scheduled daily reminders & monthly reports)
cd backend
celery -A app:celery beat --loglevel=info

# Terminal 4 — Vue 3 Frontend (:5173)
cd frontend
npm run dev
```

Once running, open **`http://localhost:5173`** in your browser.

---

## 📚 Documentation & Reports

- [SECURITY_AUDIT_REPORT.md](SECURITY_AUDIT_REPORT.md) — Security hardening audit, JWT & upload protections
- [ARCHITECTURE_CHANGES.md](ARCHITECTURE_CHANGES.md) — Architectural updates from v2.0 to v2.1
- [V2_TO_V2.1_MIGRATION_REPORT.md](V2_TO_V2.1_MIGRATION_REPORT.md) — Complete v2 → v2.1 migration report
- [BACKEND_IMPLEMENTATION_GUIDE.pdf](BACKEND_IMPLEMENTATION_GUIDE.pdf) — Extended backend feature specification

---

## 👥 Credits

| Role | Contributor | Details |
| :--- | :--- | :--- |
| **Project Creator & Core Architecture** | **SURAJ KUMAR SINGH** (`25F2003704`) | Full-stack application foundation, backend APIs, database, Redis & Celery |
| **UI / UX Design & Frontend Redesign** | **[@raunakjha26](https://github.com/raunakjha26)** | End-to-end Vue 3 interface architecture, design system, responsive component library & interactive motion |

---

<div align="center">
  <sub>Built with Flask, Vue 3, Redis & Celery · Placement Portal Application v2.1</sub>
</div>
