from functools import wraps
from flask import Blueprint, jsonify, request, send_from_directory, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt, verify_jwt_in_request
from database import db
from models import Company, PlacementDrive, Application, Student
from datetime import datetime
from cache_config import cache

company_bp = Blueprint("company",__name__,url_prefix="/api/company")
#=================helper function ===================#
def company_required():
    claims = get_jwt()
    if claims.get("role") != "company":

        return jsonify({
            "success": False,
            "message": "Access Denied"
        }), 403


def company_only(fn):
    """Verify JWT and company role before cached route execution."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        if err := company_required():
            return err
        return fn(*args, **kwargs)
    return wrapper


def _is_200_response(resp):
    status = resp[1] if isinstance(resp, tuple) else getattr(resp, "status_code", 200)
    return status == 200


def company_found_check(company):
    if company is None:
        return jsonify({
            "success": False,
            "message": "Company not found"
        }), 404
    
#=================== COMPANY DASHBORAD ==========================#

@company_bp.route("/dashboard", methods=["GET"])
@company_only
@cache.cached(timeout=300, key_prefix=lambda: f"company_dashboard_{get_jwt_identity()}", response_filter=_is_200_response)
def company_dashboard():

    user_id = get_jwt_identity()
    company = Company.query.filter_by(user_id=user_id).first()
        
    if err := company_found_check(company): return err

    total_drives = PlacementDrive.query.filter_by(company_id=company.id).count()
    pending_drives = PlacementDrive.query.filter_by(company_id=company.id,status="Pending").count()    
    approved_drives = PlacementDrive.query.filter_by(company_id=company.id,status="Approved").count()
    total_applicants = Application.query.join(PlacementDrive).filter(PlacementDrive.company_id == company.id).count()
    
    return jsonify({
        "success": True,
        "company":{

            "id":company.id,
            "company_name":company.company_name,
            "website":company.website,
            "hr_name":company.hr_name,
            "industry":company.industry

        },

        "stats":{

            "total_drives":total_drives,
            "pending_drives":pending_drives,
            "approved_drives":approved_drives,
            "total_applicants":total_applicants

        }
    }),200

#=================== DRIVE CREATION ==========================#

@company_bp.route("/drive", methods=["POST"])
@jwt_required()
def create_drive():

    if err := company_required(): return err

    user_id = get_jwt_identity()
    company = Company.query.filter_by(user_id=user_id).first()
        
    if err := company_found_check(company): return err

    data = request.get_json()
    drive = PlacementDrive(

        company_id=company.id,
        title=data["title"],
        description=data["description"],
        package=data["package"],
        location=data["location"],
        eligible_branch=data["eligible_branch"],
        eligible_cgpa=data["eligible_cgpa"],
        eligible_age=data["eligible_age"],
        
        application_deadline=datetime.strptime(data["application_deadline"],"%Y-%m-%d"),
        status="Pending",
        drive_status="Open"

    )
    db.session.add(drive)
    db.session.commit()
    cache.clear()

    return jsonify({
        "success": True,
        "message": "Drive Created Successfully"

    }), 201

#=================== GETTING DRIVE DATA ==========================#

@company_bp.route("/drives", methods=["GET"])
@company_only
@cache.cached(timeout=300, key_prefix=lambda: f"company_drives_{get_jwt_identity()}", response_filter=_is_200_response)
def get_company_drives():

    user_id = get_jwt_identity()
    company = Company.query.filter_by(user_id=user_id).first()

    if err := company_found_check(company): return err

    drives = PlacementDrive.query.filter_by(company_id=company.id).order_by(PlacementDrive.id.desc()).all()
    drive_list = []

    for drive in drives:
        applicant_count = Application.query.filter_by(drive_id=drive.id).count()
        drive_list.append({

            "id": drive.id,
            "title": drive.title,
            "description": drive.description,
            "package": drive.package,
            "location": drive.location,
            "eligible_branch": drive.eligible_branch,
            "eligible_cgpa": drive.eligible_cgpa,
            "eligible_age": drive.eligible_age,
            "application_deadline": drive.application_deadline.strftime("%Y-%m-%d"),
            "status": drive.status,
            "drive_status": drive.drive_status,
            "applicant_count": applicant_count

        })

    return jsonify({

        "success": True,
        "drives": drive_list

    }), 200

#============ APPLICANTS ==================#
@company_bp.route("/applicants", methods=["GET"])
@company_only
@cache.cached(timeout=300, key_prefix=lambda: f"company_applicants_{get_jwt_identity()}", response_filter=_is_200_response)
def get_company_applicants():

    user_id = get_jwt_identity()

    company = Company.query.filter_by(user_id=user_id).first()

    if err := company_found_check(company): return err

    applicant_list = []
    drives = PlacementDrive.query.filter_by(company_id=company.id).all()
    for drive in drives:
        for application in drive.applications:
            student = application.student
            applicant_list.append({

                "application_id": application.id,
                "student_id": student.id,
                "drive_id": drive.id,
                "student_name": student.name,
                "email": student.user.email,
                "branch": student.branch,
                "cgpa": student.cgpa,
                "phone": student.phone,
                "resume": student.resume,
                "age": student.age,
                "drive_title": drive.title,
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
                "meet_link": application.meet_link,

            })

    return jsonify({

        "success": True,
        "applicants": applicant_list

    }),200

#============= shortlist accept reject companies ==========#
@company_bp.route("/application/<int:application_id>", methods=["PUT"])
@jwt_required()
def update_application_status(application_id):
    if err := company_required(): return err
        
    user_id = get_jwt_identity()
    company = Company.query.filter_by(user_id=user_id).first()

    if err := company_found_check(company): return err

    application = Application.query.get(application_id)

    if application is None:

        return jsonify({
            "success":False,
            "message":"Application not found"

        }),404

    drive = application.placement_drive

    if drive.company_id != company.id:

        return jsonify({

            "success":False,
            "message":"Unauthorized"

        }),403

    data = request.get_json(silent=True) or {}
    allowed_statuses = {"Applied", "Shortlisted", "Interview Scheduled", "Selected", "Rejected"}
    new_status = data.get("status")
    if new_status not in allowed_statuses:
        return jsonify({
            "success": False,
            "message": "Invalid application status"
        }), 400

    application.status = new_status

    db.session.commit()
    cache.clear()
    return jsonify({

        "success":True,
        "message":"Status Updated Successfully"

    }),200

#==================Dowloading resume ===================#
@company_bp.route("/resume/<int:student_id>", methods=["GET"])
@jwt_required()
def view_resume(student_id):

    if err := company_required(): return err

    company = Company.query.filter_by(user_id=get_jwt_identity()).first()
    if err := company_found_check(company): return err

    student = Student.query.get(student_id)

    if student is None:

        return jsonify({

            "success": False,
            "message": "Student not found"

        }),404

    has_applied = (
        Application.query.join(PlacementDrive)
        .filter(
            Application.student_id == student.id,
            PlacementDrive.company_id == company.id
        )
        .first()
    )
    if has_applied is None:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 403

    if not student.resume:

        return jsonify({

            "success": False,

            "message": "Resume not uploaded"

        }),404

    return send_from_directory(
        current_app.config["UPLOAD_FOLDER"],
        student.resume,
        as_attachment=False
    )


#================== interview ========================#
@company_bp.route("/interview/<int:application_id>", methods=["PUT"])
@jwt_required()
def schedule_interview(application_id):

    if err := company_required(): return err

    company = Company.query.filter_by(user_id=get_jwt_identity()).first()

    if err := company_found_check(company): return err

    application = Application.query.get(application_id)

    if application is None:

        return jsonify({

            "success":False,
            "message":"Application not found"

        }),404

    if application.placement_drive.company_id != company.id:
        return jsonify({

            "success":False,
            "message":"Unauthorized"

        }),403

    data = request.get_json()

    application.status = "Interview Scheduled"

    application.interview_date = datetime.strptime(data["interview_date"],"%Y-%m-%d").date()

    application.interview_time = datetime.strptime(data["interview_time"],"%H:%M" ).time()

    application.interview_location = data.get("interview_location" ) or None

    application.meet_link = data.get("meet_link" ) or None

    db.session.commit()
    cache.clear()

    return jsonify({

        "success":True,

        "message":"Interview Scheduled"

    }),200

#===================== close drive ================
@company_bp.route("/drive/<int:drive_id>/close", methods=["PATCH"])
@jwt_required()
def close_drive(drive_id):

    if err := company_required(): return err

    company = Company.query.filter_by(user_id=get_jwt_identity()).first()
    if err := company_found_check(company): return err

    drive = PlacementDrive.query.get_or_404(drive_id)

    if drive.company_id != company.id:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 403

    drive.drive_status = "Closed"

    db.session.commit()
    cache.clear()

    return jsonify({

        "success":True,

        "message":"Drive Closed"

    }),200

#=============================EDIT DRIVE===========================#

@company_bp.route("/drive/<int:drive_id>", methods=["PUT"])
@jwt_required()
def edit_drive(drive_id):

    if err := company_required(): return err

    user_id = get_jwt_identity()

    company = Company.query.filter_by(user_id=user_id).first()
    if err := company_found_check(company): return err

    drive = PlacementDrive.query.get_or_404(drive_id)

    if drive.company_id != company.id:
        return jsonify({
            "success":False,
            "message":"Unauthorized"
        }),403
        
    if drive.status != "Pending":

        return jsonify({

            "success": False,

            "message": "Approved or rejected drives cannot be edited."

        }),400

    data = request.get_json()

    drive.title = data["title"]
    drive.description = data["description"]
    drive.package = data["package"]
    drive.location = data["location"]
    drive.eligible_branch = data["eligible_branch"]
    drive.eligible_cgpa = data["eligible_cgpa"]
    drive.eligible_age = data["eligible_age"]
    drive.application_deadline = datetime.strptime(data["application_deadline"],"%Y-%m-%d").date()
        
    db.session.commit()
    cache.clear()

    return jsonify({
        "success":True,
        "message":"Drive Updated Successfully"
    }),200