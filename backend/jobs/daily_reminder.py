from datetime import date, timedelta
from celery_config import celery
from models import PlacementDrive, Student, Application
from services.mail_services import send_email

TEST_MODE = False
TEST_EMAIL = "checking5552@gmail.com"

@celery.task(name="jobs.daily_reminder.send_daily_reminders")
def send_daily_reminders():
    print("Running Daily Reminder Job")

    # Closing within 5 days
    target_date = date.today() + timedelta(days=5)
    reminder_data = {}

    drives = PlacementDrive.query.filter(
        PlacementDrive.status == "Approved",
        PlacementDrive.drive_status == "Open"
    ).all()

    for drive in drives:
        # Convert DateTime to Date safely
        deadline_date = drive.application_deadline.date() if hasattr(drive.application_deadline, 'date') else drive.application_deadline

        if deadline_date < date.today() or deadline_date > target_date:
            continue

        students = Student.query.filter_by(is_blacklisted=False).all()

        for student in students:
            
            branch_ok = (
                drive.eligible_branch.strip().lower() == "all branches"
                or student.branch.strip().lower() == drive.eligible_branch.strip().lower()
            )

            eligible = (
                student.cgpa >= drive.eligible_cgpa
                and student.age <= drive.eligible_age
                and branch_ok
            )

            if not eligible:
                continue

            already_applied = Application.query.filter_by(
                student_id=student.id,
                drive_id=drive.id
            ).first()

            if already_applied:
                continue

            if student.id not in reminder_data:
                reminder_data[student.id] = {
                    "student": student,
                    "drives": []
                }

            reminder_data[student.id]["drives"].append(drive)

    for data in reminder_data.values():
        student = data["student"]
        drives = data["drives"]

        body = f"Hello {student.name},\n\nThe following placement drives are closing soon:\n\n"

        for drive in drives:
            body += f"Company : {drive.company.company_name}\n"
            body += f"Role    : {drive.title}\n"
            body += f"Package : {drive.package} LPA\n"
            body += f"Deadline: {drive.application_deadline.strftime('%Y-%m-%d')}\n"
            body += "-" * 40 + "\n"

        body += "\nPlease log in to the portal and apply before the deadline.\n\nRegards,\nPlacement Portal"

        recipients = [TEST_EMAIL] if TEST_MODE else [student.user.email]

        send_email(
            subject="Placement Portal - Daily Reminder",
            recipients=recipients,
            body=body
        )

    print("Daily Reminder Completed")




















    

# @celery.task(name="jobs.daily_reminder.send_daily_reminders")
# def send_daily_reminders():

#     print("Running Daily Reminder Job")

#     # Get all currently available drives
#     drives = PlacementDrive.query.filter(
#         PlacementDrive.status == "Approved",
#         PlacementDrive.drive_status == "Open"
#     ).all()

#     print(f"Found {len(drives)} available drives")

#     # Get all students
#     students = Student.query.all()

#     print(f"Sending reminders to {len(students)} students")

#     for student in students:

#         body = f"""Hello {student.name},

# The following placement drives are currently available:

# """

#         for drive in drives:

#             body += f"""
# --------------------------------------------

# Company   : {drive.company.company_name}
# Role      : {drive.title}
# Package   : {drive.package}
# Location  : {drive.location}
# Deadline  : {drive.application_deadline.strftime("%d-%m-%Y")}

# """

#         body += """
# --------------------------------------------

# Please visit the Placement Portal for more details.

# Regards,
# Placement Portal
# """

#         recipients = (
#             [TEST_EMAIL]
#             if TEST_MODE
#             else
#             [student.user.email]
#         )

#         print(f"Sending reminder to {recipients}")

#         send_email(
#             subject="Placement Portal - Available Drives",
#             recipients=recipients,
#             body=body
#         )

#     print("Daily Reminder Completed")