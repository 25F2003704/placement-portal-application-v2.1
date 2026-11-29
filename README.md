
# Placement Portal Application V2

MAD-II Placement Portal V2 is a full-stack campus placement management system built using Flask, Vue.js, SQLite, Redis, and Celery.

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


placement-portal/
├── backend/
├── frontend/
├── start.bat
├── stop.bat
├── requirements.txt
└── README.md

## To start this 

cd backend
python app.py

cd backend
celery -A app:celery worker --pool=solo --loglevel=info

cd backend
celery -A app:celery beat --loglevel=info

cd frontend
npm run dev


