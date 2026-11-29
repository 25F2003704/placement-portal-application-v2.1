from functools import wraps
from flask import Blueprint, jsonify, request, current_app, send_from_directory
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity, verify_jwt_in_request
from database import db
from models import Student, Application, Company, PlacementDrive
import os
from werkzeug.utils import secure_filename
from cache_config import cache
from jobs.export_csv import export_student_applications
from celery_config import celery

student_bp = Blueprint("student",__name__,url_prefix="/api/student")

#=================helper functions==================#
def student_required():
    claims = get_jwt()
    if claims.get("role") != "student":

        return jsonify({
            "success": False,
            "message": "Access Denied"
        }), 403


def student_only(fn):
    """Verify JWT and student role before cached route execution."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        if err := student_required():
            return err
        return fn(*args, **kwargs)
    return wrapper


def _is_200_response(resp):
    status = resp[1] if isinstance(resp, tuple) else getattr(resp, "status_code", 200)
    return status == 200


def student_found_check(student):
    if student is None:
        return jsonify({
            "success": False,
            "message": "Student not found"
        }), 404


#========================== STUDENT DASHBOARD =================#
@student_bp.route("/dashboard", methods=["GET"])
@student_only
@cache.cached(timeout=300, key_prefix=lambda: f"student_dashboard_{get_jwt_identity()}", response_filter=_is_200_response)
def student_dashboard():

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()
    if err := student_found_check(student): return err

    total = Application.query.filter_by(student_id=student.id).count()        
    pending = Application.query.filter_by(student_id=student.id,status="Applied").count()        
    shortlisted = Application.query.filter_by(student_id=student.id,status="Shortlisted").count()       
    selected = Application.query.filter_by(student_id=student.id,status="Selected").count()
    return jsonify({
        "success": True,

        "student": {

            "id": student.id,
            "name": student.name,
            "email": student.user.email,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "age":student.age,
            "contact":student.phone,
            "resume_uploaded": bool(student.resume)

          },
        "stats": {
            "total": total,
            "pending": pending,
            "shortlisted": shortlisted,
            "selected": selected
        }
    }), 200
#=========================== GETTING DRIVE DATA AND SEDING THERE =================================#
@student_bp.route("/drives", methods=["GET"])
@student_only
@cache.cached(timeout=300, key_prefix=lambda: f"student_drives_{get_jwt_identity()}", response_filter=_is_200_response)
def get_student_drives():

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()
    
    if err := student_found_check(student): return err     
    
    company_list = []

    companies = Company.query.filter_by(is_blacklisted=False).all()
    for company in companies:

        drives = (PlacementDrive.query.filter_by(           
                company_id=company.id,
                drive_status = "Open",
                status="Approved").all())

        drive_list = []

        for drive in drives:
            branch_ok = (
                drive.eligible_branch.strip().lower() == "all branches"
                or
                student.branch.strip().lower() == drive.eligible_branch.strip().lower()
            )
            is_eligible = (
                student.cgpa >= drive.eligible_cgpa
                and
                student.age <= drive.eligible_age
                and branch_ok
                )
            
            drive_list.append({

                "id": drive.id,
                "title": drive.title,
                "description": drive.description,
                "package": drive.package,
                "location": drive.location,
                "eligible_branch": drive.eligible_branch,
                "eligible_cgpa": drive.eligible_cgpa,
                "eligible_age": drive.eligible_age,
                "application_deadline":drive.application_deadline.strftime("%Y-%m-%d"),
                "is_eligible": is_eligible,

                "drive_status": drive.drive_status

            })

        if not drive_list:
            continue
        company_list.append({

            "company":{
                "id": company.id,
                "company_name": company.company_name,
                "website": company.website,
                "hr_name": company.hr_name

            },
            "drives": drive_list

        })

    return jsonify({

        "success": True,
        "companies": company_list

    }),200


#=========================GETTING APPLICATIONS DATA====================#
@student_bp.route("/applications", methods=["GET"])
@student_only
@cache.cached(
    timeout=300,
    key_prefix=lambda: f"student_applications_{get_jwt_identity()}",
    response_filter=_is_200_response,
)
def get_student_applications():

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()

    if err := student_found_check(student): return err

    applications = (Application.query.filter_by(student_id=student.id).order_by(Application.id.desc()).all())
    application_list = []

    for application in applications:

        drive = application.placement_drive
        company = drive.company

        application_list.append({

            "id": application.id,
            "application": {
                "status": application.status,
                "applied_date": application.application_date.strftime("%Y-%m-%d"),
                "interview_date": (
                    application.interview_date.strftime("%Y-%m-%d")
                    if application.interview_date else None
                ),
                "interview_time": (
                    application.interview_time.strftime("%H:%M")
                    if application.interview_time else None
                ),

                "interview_location": application.interview_location,
                "meet_link": application.meet_link

            },

            "company": {

                "id": company.id,
                "company_name": company.company_name,
                "website": company.website,
                "email": company.user.email,
                "hr_contact": company.hr_name

            },

            "drive": {

                "id": drive.id,
                "title": drive.title,
                "description": drive.description,
                "package": drive.package,
                "location": drive.location,
                "eligible_branch": drive.eligible_branch,
                "eligible_cgpa": drive.eligible_cgpa,
                "eligible_age": drive.eligible_age,
                "drive_status": drive.drive_status,
                "application_deadline": drive.application_deadline.strftime("%Y-%m-%d")

            }

        })
    return jsonify({
        "success":True,
        "applications":application_list

    }),200

#==================== APPLY ========================#
@student_bp.route("/apply", methods=["POST"])
@jwt_required()
def apply_drive():

    if err := student_required(): return err

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()

    if err := student_found_check(student): return err

    if student.is_blacklisted:
        return jsonify({
            "success": False,
            "message": "Your account has been blacklisted"
        }), 403

    data = request.get_json(silent=True) or {}
    drive_id = data.get("drive_id")
    if drive_id is None:
        return jsonify({
            "success": False,
            "message": "drive_id is required"
        }), 400

    drive = PlacementDrive.query.get(drive_id)
    if drive is None:

        return jsonify({
            "success":False,
            "message":"Drive not found"

        }),404

    if drive.status != "Approved":
        return jsonify({
            "success":False,
            "message":"Drive is not approved"
        }),400

    if drive.drive_status != "Open":
        return jsonify({
            "success":False,
            "message":"Drive is closed"
        }),400

    if drive.company.is_blacklisted:

        return jsonify({
            "success":False,
            "message":"Company is blacklisted"
        }),400

    existing = Application.query.filter_by(student_id=student.id,drive_id=drive.id).first()

    if existing:
        return jsonify({
            "success":False,
            "message":"Already Applied"
        }),400

    application = Application(student_id=student.id,drive_id=drive.id,status="Applied")

    db.session.add(application)
    db.session.commit()
    cache.clear()

    return jsonify({

        "success":True,

        "message":"Application Submitted Successfully"

    }),201
#==================== upload_resume ========================#

@student_bp.route("/upload_resume", methods=["POST"])
@jwt_required()
def upload_resume():

    if err := student_required(): return err

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()
    if err := student_found_check(student): return err

    if "resume" not in request.files:
        return jsonify({
            "success":False,
            "message":"No file selected"
        }),400

    file = request.files["resume"]

    if file.filename == "":
        return jsonify({
            "success":False,
            "message":"No file selected"
        }),400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({
            "success": False,
            "message": "Only PDF resumes are allowed."
        }), 400

    header = file.stream.read(5)
    file.stream.seek(0)
    if header != b"%PDF-":
        return jsonify({
            "success": False,
            "message": "Invalid PDF file."
        }), 400

    filename = secure_filename(f"student_{student.id}.pdf")
    filepath = os.path.join(current_app.config["UPLOAD_FOLDER"],filename)
    if os.path.exists(filepath):
        os.remove(filepath)
        

    file.save(filepath)
    student.resume = filename
    db.session.commit()
    cache.clear()

    return jsonify({
        "success":True,
        "message":"Resume uploaded successfully"
    }),200
#================= EDIT PROFILE ====================#

@student_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():

    if err := student_required(): return err

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()

    if err := student_found_check(student): return err

    data = request.get_json()

    student.name = data["name"]
    student.branch = data["branch"]
    student.cgpa = data["cgpa"]
    student.age = data["age"]
    student.phone = data["contact"]

    db.session.commit()
    cache.clear()

    return jsonify({

        "success":True,

        "message":"Profile Updated Successfully"

    }),200
#=================== EXPORT ==========================#

@student_bp.route("/export", methods=["POST"])
@jwt_required()
def export_csv():

    if err := student_required(): return err

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()
    if err := student_found_check(student): return err

    task = export_student_applications.delay(student.id)

    return jsonify({

        "success": True,
        "message": "CSV Export Started",
        "task_id": task.id

    }),200
#=================== dowloading csv file ==========================#
@student_bp.route("/download/<filename>", methods=["GET"])
@jwt_required()
def download_csv(filename):

    if err := student_required(): return err

    user_id = get_jwt_identity()
    student = Student.query.filter_by(user_id=user_id).first()
    if err := student_found_check(student): return err

    safe_filename = os.path.basename(filename)
    if safe_filename != filename or not safe_filename.startswith(f"student_{student.id}_"):
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 403

    folder = os.path.join( os.path.dirname(__file__), "..","exports" )
    folder = os.path.abspath(folder)

    return send_from_directory(folder, safe_filename, as_attachment=True)

#=================== EXPORT  status==========================#
@student_bp.route("/export/status/<task_id>", methods=["GET"])
@jwt_required()
def export_status(task_id):

    if err := student_required(): return err

    task = celery.AsyncResult(task_id)

    if task.state == "PENDING":
        return jsonify({"status": "PENDING"}), 200

    elif task.state == "SUCCESS":
        return jsonify({
            "status": "SUCCESS",
            "filename": task.result
        }), 200

    elif task.state == "FAILURE":
        return jsonify({"status": "FAILURE"}), 200

    return jsonify({"status": task.state}), 200