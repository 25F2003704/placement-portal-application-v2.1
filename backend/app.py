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
app.config["broker_url"] = "redis://localhost:6379/0"
app.config["result_backend"] = "redis://localhost:6379/0"
app.config["CACHE_TYPE"] = "RedisCache"
app.config["CACHE_REDIS_HOST"] = "localhost"
app.config["CACHE_REDIS_PORT"] = 6379
app.config["CACHE_DEFAULT_TIMEOUT"] = 300

# Mail Configuration
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = "placement.portal.v2@gmail.com"
app.config["MAIL_PASSWORD"] = "enter the app pass"
app.config["MAIL_DEFAULT_SENDER"] = "placement.portal.v2@gmail.com"

# Extensions Initialization
jwt = JWTManager(app)
db.init_app(app)
CORS(app, supports_credentials=True)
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
    admin = User.query.filter_by(email="admin@gmail.com").first()
    if admin is None:
        admin = User(
            email="admin@gmail.com",
            role="admin"
        )
        admin.set_password("a1")
        db.session.add(admin)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)