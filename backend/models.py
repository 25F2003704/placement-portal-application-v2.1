from database import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# USERS

class User(db.Model):

    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime,default=db.func.current_timestamp())
        
    student = db.relationship("Student",backref="user",uselist=False)
    
    company = db.relationship("Company",backref="user",uselist=False)
        
    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f"<User {self.email}>"


# student

class Student(db.Model):

    __tablename__ = "student"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(12), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    branch = db.Column(db.String(100), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    resume = db.Column(db.String(200))

    is_blacklisted = db.Column(db.Boolean,default=False)
    created_at = db.Column( db.DateTime,default=db.func.current_timestamp() )

    applications = db.relationship("Application",backref="student",cascade="all, delete-orphan" )

    def __repr__(self):
        return f"<Student {self.name}>"


# company

class Company(db.Model):

    __tablename__ = "company"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    company_name = db.Column(db.String(150),  nullable=False)
    website = db.Column(db.String(200))
    industry = db.Column(db.String(100))
    hr_name = db.Column(db.String(100))

    approval_status = db.Column(db.String(50),default="Pending")
    is_blacklisted = db.Column(db.Boolean,default=False)

    created_at = db.Column( db.DateTime,default=db.func.current_timestamp())
    
    placement_drives = db.relationship("PlacementDrive",backref="company",cascade="all, delete-orphan")
        
    def __repr__(self):
        return f"<Company {self.company_name}>"


# placement drive

class PlacementDrive(db.Model):

    __tablename__ = "placement_drive"

    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer,db.ForeignKey("company.id"),nullable=False)
    title = db.Column(db.String(150),nullable=False )
    description = db.Column(db.Text)

    eligible_branch = db.Column( db.String(100),nullable=False )
    eligible_cgpa = db.Column(db.Float,nullable=False)
    eligible_age = db.Column(db.Integer,nullable=False)

    package = db.Column(db.Float)
    location = db.Column(db.String(100))

    application_deadline = db.Column(db.DateTime,nullable=False)
        
    status = db.Column(db.String(50),default="Pending")
    drive_status = db.Column(db.String(20),default="Open")
    created_at = db.Column( db.DateTime,default=db.func.current_timestamp() )
       

    applications = db.relationship("Application",backref="placement_drive", cascade="all, delete-orphan" )
    def __repr__(self):
        return f"<PlacementDrive {self.title}>"


# application

class Application(db.Model):

    __tablename__ = "application"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer,db.ForeignKey("student.id"),nullable=False)
    drive_id = db.Column(db.Integer,db.ForeignKey("placement_drive.id"),nullable=False)
    application_date = db.Column(db.DateTime,default=db.func.current_timestamp())
    status = db.Column(db.String(50),default="Applied" )

    interview_date = db.Column(db.Date)
    interview_time = db.Column(db.Time)
    interview_location = db.Column(db.String(255))
    meet_link = db.Column(db.String(500))
    
    __table_args__ = (
    db.UniqueConstraint(
        "student_id",
        "drive_id",
        name="unique_student_drive"
    ),
    )

    def __repr__(self):
        return f"<Application {self.id}>"