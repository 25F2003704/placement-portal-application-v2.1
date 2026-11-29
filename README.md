
# Placement Portal Application V2.1

MAD-II Placement Portal V2.1 is a security-hardened and UI-modernized full-stack campus placement management system derived from Placement Portal Application V2, built using Flask, Vue.js, SQLite, Redis, and Celery.

## Tech Stack

- **Frontend:** Vue.js, Vue Router, Bootstrap
- **Backend:** Flask, Flask-JWT-Extended, SQLAlchemy
- **Database:** SQLite
- **Caching:** Redis
- **Background Jobs:** Celery, Celery Beat
- **Email:** Gmail SMTP

## Features

### Admin
- Manage students and companies
- Approve/reject companies
- Approve/reject placement drives
- View applications and placement data

### Company
- Manage company profile
- Create and manage placement drives
- View applicants
- Update application status

### Student
- Manage profile
- Upload resume
- View eligible placement drives
- Apply for drives
- Track application status
- Export applications as CSV

### Additional Features
- JWT authentication and role-based authorization
- Redis API caching
- Cache invalidation after data changes
- Asynchronous CSV export using Celery
- Daily reminder emails
- Monthly placement reports
- Celery Beat scheduled jobs

## Project Structure


placement-portal-application-v2.1/
├── backend/
│   └── requirements.txt
├── frontend/
├── .env.example
├── start.bat
├── stop.bat
├── SECURITY_AUDIT_REPORT.md
├── ARCHITECTURE_CHANGES.md
├── V2_TO_V2.1_MIGRATION_REPORT.md
└── README.md

## Setup & Installation

1. **Backend dependencies:**
   ```sh
   cd backend
   pip install -r requirements.txt
   ```
2. **Frontend dependencies:**
   ```sh
   cd frontend
   npm install
   ```
3. **Redis server:** Ensure Redis is running on `localhost:6379` (required for caching and Celery).

## Environment Variables Setup

1. Copy `.env.example` to `.env` in the repository root and replace placeholder values (never commit `.env`):
   ```sh
   cp .env.example .env
   ```
2. Key configuration variables:
   - `SECRET_KEY` — Strong random secret key for Flask
   - `JWT_SECRET_KEY` — Strong random secret key for JWT signing
   - `SQLALCHEMY_DATABASE_URI` — Database URI (defaults to `sqlite:///placement_portal.db`)
   - `CORS_ORIGINS` — Comma-separated allowed frontend origins (defaults to `http://localhost:5173,http://127.0.0.1:5173`)
   - `MAX_UPLOAD_SIZE_BYTES` — Max resume upload size in bytes (defaults to `5242880` / 5 MB)
   - `FLASK_DEBUG` — Enable Flask debug mode (`False` by default)
   - `CELERY_BROKER_URL` / `CELERY_RESULT_BACKEND` — Redis URLs for Celery
   - `CACHE_REDIS_HOST` / `CACHE_REDIS_PORT` — Redis cache host and port
   - `MAIL_SERVER`, `MAIL_PORT`, `MAIL_USE_TLS`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_DEFAULT_SENDER` — SMTP email configuration
   - `ADMIN_EMAIL`, `ADMIN_PASSWORD` — Initial admin credentials (seeds admin user when both are set)
   - `TEST_MODE`, `TEST_EMAIL` — Optional test recipient override for daily reminder emails

   When `python-dotenv` is installed (included in `backend/requirements.txt`), `.env` is loaded automatically on startup.

## To start this 

cd backend
python app.py

cd backend
celery -A app:celery worker --pool=solo --loglevel=info

cd backend
celery -A app:celery beat --loglevel=info

cd frontend
npm run dev


