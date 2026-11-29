import os
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from database import db
from models import User, Student, Company, PlacementDrive, Application
from controllers.authentication_apis import auth_bp
from controllers.admin_apis import admin_bp
from controllers.company_apis import company_bp
from controllers.student_apis import student_bp
from celery_config import make_celery, celery
from cache_config import cache
from services.mail_services import mail

# Initialize App
app = Flask(__name__)
app.config.from_object(Config)

# Broker Cache Setup
app.config["broker_url"] = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
app.config["result_backend"] = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
app.config["CACHE_TYPE"] = "RedisCache"
app.config["CACHE_REDIS_HOST"] = os.getenv("CACHE_REDIS_HOST", "localhost")
app.config["CACHE_REDIS_PORT"] = int(os.getenv("CACHE_REDIS_PORT", 6379))
app.config["CACHE_DEFAULT_TIMEOUT"] = 300

# Mail Configuration
app.config["MAIL_SERVER"] = os.getenv("MAIL_SERVER", "smtp.gmail.com")
app.config["MAIL_PORT"] = int(os.getenv("MAIL_PORT", 587))
app.config["MAIL_USE_TLS"] = os.getenv("MAIL_USE_TLS", "True").lower() in ("true", "1", "yes")
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")
app.config["MAIL_DEFAULT_SENDER"] = os.getenv("MAIL_DEFAULT_SENDER") or os.getenv("MAIL_USERNAME")

# Extensions Initialization
jwt = JWTManager(app)
db.init_app(app)
cors_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if origin.strip()
]
CORS(app, origins=cors_origins, supports_credentials=True)
mail.init_app(app)
cache.init_app(app)

# Celery Initialization and Import Tasks 
make_celery(app)
import jobs.daily_reminder
import jobs.monthly_report
import jobs.export_csv

# Upload Folder Setup
UPLOAD_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), "uploads"))
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = int(os.getenv("MAX_UPLOAD_SIZE_BYTES", 5 * 1024 * 1024))
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(company_bp)
app.register_blueprint(student_bp)

# Default Admin Seeding
with app.app_context():
    db.create_all()
    admin_email = os.getenv("ADMIN_EMAIL")
    admin_password = os.getenv("ADMIN_PASSWORD")
    if admin_email and admin_password:
        admin = User.query.filter_by(email=admin_email).first()
        if admin is None:
            admin = User(
                email=admin_email,
                role="admin"
            )
            admin.set_password(admin_password)
            db.session.add(admin)
            db.session.commit()

if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "False").lower() in ("true", "1", "yes")
    app.run(debug=debug_mode)