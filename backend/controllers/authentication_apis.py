from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

from database import db
from models import User, Company, Student
from cache_config import cache
auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


# -------------------- LOGIN -------------------- #

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    user = User.query.filter_by(email=email).first()

    # Email Check
    if user is None:
        return jsonify({
            "success": False,
            "message": "Invalid Email"
        }), 404

    # Password Check
    if not user.check_password(password):
        return jsonify({
            "success": False,
            "message": "Invalid Password"
        }), 401

    # User Active Check
    if not user.is_active:
        return jsonify({
            "success": False,
            "message": "Your account has been disabled. Please contact the administrator."
        }), 403

    # Student Check
    if user.role == "student":

        student = user.student

        if student is None:
            return jsonify({
                "success": False,
                "message": "Student profile not found."
            }), 404

        if student.is_blacklisted:
            return jsonify({
                "success": False,
                "message": "Your account has been blacklisted."
            }), 403

    # Company Check
    elif user.role == "company":

        company = user.company

        if company is None:
            return jsonify({
                "success": False,
                "message": "Company profile not found."
            }), 404
        
        if company.is_blacklisted:
            return jsonify({
                "success": False,
                "message": "your account has been blacklisted"
            }), 403
        if company.approval_status == "Pending":
            return jsonify({
                "success": False,
                "message": "Your account is waiting for admin approval."
            }), 403
        if company.approval_status == "Rejected":
            return jsonify({
                "success": False,
                "message": "Your account has been rejected by admin."
            }), 403
        
    # ---------------- JWT Token ---------------- #

    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "role": user.role
        }
    )

    return jsonify({
        "success": True,
        "message": "Login Successful",
        "token": access_token,
        "user_id": user.id,
        "role": user.role
    }), 200


# -------------------- STUDENT REGISTER -------------------- #

@auth_bp.route("/student/register", methods=["POST"])
def student_register():

    data = request.get_json(silent=True) or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    age = data.get("age")
    cgpa = data.get("cgpa")
    phone = data.get("phone")
    branch = data.get("branch")

    if not all([name, email, password, phone, branch]) or age is None or cgpa is None:
        return jsonify({
            "success": False,
            "message": "All required fields must be provided"
        }), 400

    user = User.query.filter_by(email=email).first()

    if user is not None:
        return jsonify({
            "success": False,
            "message": "Email already registered"
        }), 400

    new_user = User(
        email=email,
        role="student"
    )

    new_user.set_password(password)

    try:

        db.session.add(new_user)
        db.session.flush()

        new_student = Student(
            user_id=new_user.id,
            name=name,
            phone=phone,
            age=age,
            branch=branch,
            cgpa=cgpa,
            resume=None
        )

        db.session.add(new_student)
        db.session.commit()
        cache.clear()

    except Exception:

        db.session.rollback()

        return jsonify({
            "success": False,
            "message": "Student registration failed"
        }), 500

    return jsonify({
        "success": True,
        "message": "Student registered successfully. You can now log in."
    }), 201


# -------------------- COMPANY REGISTER -------------------- #

@auth_bp.route("/company/register", methods=["POST"])
def company_register():

    data = request.get_json(silent=True) or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    industry = data.get("industry")
    hr_name = data.get("hr_name")
    website = data.get("website")

    if not all([name, email, password, industry, hr_name]):
        return jsonify({
            "success": False,
            "message": "All required fields must be provided"
        }), 400

    user = User.query.filter_by(email=email).first()

    if user is not None:
        return jsonify({
            "success": False,
            "message": "Email already registered"
        }), 400

    new_user = User(
        email=email,
        role="company"
    )

    new_user.set_password(password)

    try:

        db.session.add(new_user)
        db.session.flush()

        new_company = Company(
            user_id=new_user.id,
            company_name=name,
            website=website,
            industry=industry,
            hr_name=hr_name
        )

        db.session.add(new_company)
        db.session.commit()
        cache.clear()

    except Exception:

        db.session.rollback()

        return jsonify({
            "success": False,
            "message": "Company registration failed"
        }), 500

    return jsonify({
        "success": True,
        "message": "Company registered successfully. Please wait for admin approval before logging in."
    }), 201