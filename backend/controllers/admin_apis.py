from functools import wraps
from flask import Blueprint, request, jsonify, send_from_directory, current_app
from flask_jwt_extended import jwt_required, get_jwt, verify_jwt_in_request, get_jwt_identity
from database import db
from cache_config import cache

from models import User, Company, Student, Application, PlacementDrive
import os


admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")

#=======================HELPER FUNCTIONS ======================#
def admin_required():

    claims = get_jwt()

    if claims.get("role") != "admin":
        return jsonify({
            "success": False,
            "message": "Access Denied"
        }), 403


def _is_200_response(resp):
    status = resp[1] if isinstance(resp, tuple) else getattr(resp, "status_code", 200)
    return status == 200


def admin_only(fn):
    """Verify JWT and admin role before cached route execution."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        if err := admin_required():
            return err
        return fn(*args, **kwargs)
    return wrapper

#=================== ADMIN DASHBOAD ==========================#

@admin_bp.route("/dashboard", methods=["GET"])
@admin_only
@cache.cached(timeout=300, response_filter=_is_200_response)
def admin_dashboard():

    admin = (
        User.query.filter_by(id=get_jwt_identity(), role="admin").first()
        or User.query.filter_by(role="admin").first()
    )
    if admin is None:
        return jsonify({
            "success": False,
            "message": "Admin not found"
        }), 404

    return jsonify({

        "success": True,

        "admin": {
            "id": admin.id,
            "email": admin.email
        },

        "stats": {

            "total_students": Student.query.count(),
            "total_companies": Company.query.count(),
            "total_drives": PlacementDrive.query.count(),
            "total_applications": Application.query.count()

        }

    }), 200

#=================== COMPANY DATA FETCHING ==========================#

@admin_bp.route("/companies", methods=["GET"])
@admin_only
@cache.cached(timeout=300, response_filter=_is_200_response)
def get_companies():

    companies = Company.query.all()

    company_list = []

    for company in companies:

        company_list.append({

            "id": company.id,
            "company_name": company.company_name,
            "email": company.user.email,
            "hr_name": company.hr_name,
            "website": company.website,
            "industry": company.industry,
            "approval_status": company.approval_status,
            "is_blacklisted": company.is_blacklisted,
            "created_at" : company.created_at,
            "total_drives": len(company.placement_drives),

            "active_drives": len(
                [
                    drive
                    for drive in company.placement_drives
                    if drive.drive_status == "Open"
                ]
            )

        })

    return jsonify({

        "success": True,
        "companies": company_list

    }), 200

#=================== STUDENT DATA FETCHING ==========================#

@admin_bp.route("/students", methods=["GET"])
@admin_only
@cache.cached(timeout=300, response_filter=_is_200_response)
def get_students():

    students = Student.query.all()

    student_list = []

    for student in students:

        student_list.append({

            "id": student.id,
            "name": student.name,
            "email": student.user.email,
            "phone": student.phone,
            "age": student.age,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "resume": bool(student.resume),
            "created_at": student.created_at,
            "is_blacklisted": student.is_blacklisted

        })

    return jsonify({

        "success": True,
        "students": student_list

    }), 200

#=================== DRIVE DATA FETCHING ==========================#

@admin_bp.route("/drives", methods=["GET"])
@admin_only
@cache.cached(timeout=300, response_filter=_is_200_response)
def get_drives():

    drives = PlacementDrive.query.all()

    drive_list = []

    for drive in drives:

        drive_list.append({

        "company":{
            "id": drive.company.id,
            "company_name": drive.company.company_name,
            "website": drive.company.website,
            "hr_name": drive.company.hr_name,
            "email": drive.company.user.email

        },

        "drive":{
            "id": drive.id,
            "title": drive.title,
            "description": drive.description,
            "package": drive.package,
            "location": drive.location,
            "eligible_branch": drive.eligible_branch,
            "eligible_cgpa": drive.eligible_cgpa,
            "eligible_age": drive.eligible_age,
            "deadline": drive.application_deadline.strftime("%Y-%m-%d"),
            "status": drive.status,
            "drive_status": drive.drive_status,

            "created_at": drive.created_at,
            "created_by": drive.company.company_name,

            "applicant_count": len([a for a in drive.applications if a.status=="Applied"]),

            "shortlisted_count": len([a for a in drive.applications if a.status=="Shortlisted" or a.status=="Interview Scheduled"]),

            "selected_count": len([a for a in drive.applications if a.status=="Selected"]),

            "rejected_count": len([app for app in drive.applications if app.status=="Rejected" ])
        }
})

    return jsonify({

        "success": True,
        "drives": drive_list

    }), 200


#=================== APPLICANT DATA FETCHING ==========================#

@admin_bp.route("/applications", methods=["GET"])
@admin_only
@cache.cached(timeout=300, response_filter=_is_200_response)
def get_applications():

    applications = Application.query.all()

    application_list = []

    for application in applications:

        application_list.append({

    "id": application.id,

    "student":{

        "id": application.student.id,
        "name": application.student.name,
        "email": application.student.user.email,
        "phone": application.student.phone,
        "age": application.student.age,
        "branch": application.student.branch,
        "cgpa": application.student.cgpa,
        "resume": application.student.resume,
        "resume_uploaded":bool(application.student.resume)

    },

    "company":{

        "id": application.placement_drive.company.id,
        "company_name": application.placement_drive.company.company_name,
        "website": application.placement_drive.company.website,
        "email": application.placement_drive.company.user.email,
        "hr_name": application.placement_drive.company.hr_name

    },

    "drive":{

        "id": application.placement_drive.id,
        "title": application.placement_drive.title,
        "package": application.placement_drive.package,
        "location": application.placement_drive.location,
        "status": application.placement_drive.status,
        "drive_status": application.placement_drive.drive_status

    },

    "application":{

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

    }

})

    return jsonify({

        "success": True,
        "applications": application_list

    }), 200

#=================== APPROVE COMPANY ==========================#

@admin_bp.route("/company/<int:company_id>/approve", methods=["PUT"])
@jwt_required()
def approve_company(company_id):

    if err := admin_required(): return err

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({
            "success": False,
            "message": "Company not found"
        }), 404

    company.approval_status = "Approved"

    db.session.commit()
    cache.clear()

    return jsonify({
        "success": True,
        "message": "Company Approved Successfully"
    }), 200

#=================== REJECT COMPANY ==========================#

@admin_bp.route("/company/<int:company_id>/reject", methods=["PUT"])
@jwt_required()
def reject_company(company_id):

    if err := admin_required(): return err

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({
            "success": False,
            "message": "Company not found"
        }), 404

    company.approval_status = "Rejected"

    db.session.commit()
    cache.clear()

    return jsonify({
        "success": True,
        "message": "Company Rejected Successfully"
    }), 200

#=================== BLOCK/UNBLOCK COMPANY ==========================#

@admin_bp.route("/company/<int:company_id>/toggle-block", methods=["PUT"])
@jwt_required()
def toggle_company_block(company_id):

    if err := admin_required(): return err

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({
            "success": False,
            "message": "Company not found"
        }), 404

    company.is_blacklisted = not company.is_blacklisted

    db.session.commit()
    cache.clear()

    return jsonify({

        "success": True,

        "message":
            "Company Blocked"
            if company.is_blacklisted
            else "Company Unblocked"

    }), 200

#=================== BLOCK/UNBLOCK STUDENT ==========================#

@admin_bp.route("/student/<int:student_id>/toggle-block", methods=["PUT"])
@jwt_required()
def toggle_student_block(student_id):

    if err := admin_required(): return err

    student = Student.query.get(student_id)

    if student is None:
        return jsonify({
            "success": False,
            "message": "Student not found"
        }), 404

    student.is_blacklisted = not student.is_blacklisted

    db.session.commit()
    cache.clear()

    return jsonify({

        "success": True,

        "message":
            "Student Blocked"
            if student.is_blacklisted
            else "Student Unblocked"

    }), 200

#=================== ARPPOVE DRIVE ==========================#

@admin_bp.route("/drive/<int:drive_id>/approve", methods=["PUT"])
@jwt_required()
def approve_drive(drive_id):

    if err := admin_required(): return err

    drive = PlacementDrive.query.get(drive_id)

    if drive is None:
        return jsonify({
            "success": False,
            "message": "Drive not found"
        }), 404

    drive.status = "Approved"

    db.session.commit()
    cache.clear()

    return jsonify({
        "success": True,
        "message": "Drive Approved Successfully"
    }), 200

#=================== REJECT  DRIVE ==========================#

@admin_bp.route("/drive/<int:drive_id>/reject", methods=["PUT"])
@jwt_required()
def reject_drive(drive_id):

    if err := admin_required(): return err

    drive = PlacementDrive.query.get(drive_id)

    if drive is None:
        return jsonify({
            "success": False,
            "message": "Drive not found"
        }), 404

    drive.status = "Rejected"

    db.session.commit()
    cache.clear()

    return jsonify({
        "success": True,
        "message": "Drive Rejected Successfully"

    }), 200

#============================= close drive====================
@admin_bp.route("/drive/<int:drive_id>/close", methods=["PATCH"])
@jwt_required()
def close_drive_admin(drive_id):

    if err := admin_required(): return err

    drive = PlacementDrive.query.get_or_404(drive_id)

    if drive.status != "Approved":

        return jsonify({
            "success": False,
            "message": "Only approved drives can be closed."
        }), 400

    if drive.drive_status == "Closed":

        return jsonify({
            "success": False,
            "message": "Drive already closed."
        }), 400

    drive.drive_status = "Closed"

    db.session.commit()
    cache.clear()

    return jsonify({

        "success": True,
        "message": "Drive closed successfully."

    }), 200

#========================= downloading resume ===================
@admin_bp.route("/resume/<int:student_id>", methods=["GET"])
@jwt_required()
def download_resume(student_id):

    if err := admin_required(): return err

    student = Student.query.get_or_404(student_id)

    if not student.resume:

        return jsonify({

            "success": False,
            "message": "Resume not found"

        }),404

    return send_from_directory(

        current_app.config["UPLOAD_FOLDER"],
        student.resume,

        as_attachment=True

    )
