from celery import Celery
from celery.schedules import crontab

celery = Celery()


def make_celery(app):

    celery.conf.broker_url = app.config["broker_url"]

    celery.conf.result_backend = app.config["result_backend"]

    celery.conf.update(app.config)

    class ContextTask(celery.Task):

        def __call__(self, *args, **kwargs):

            with app.app_context():

                return self.run(*args, **kwargs)

    celery.Task = ContextTask

    celery.conf.beat_schedule = {

        "daily-reminder": {

            "task": "jobs.daily_reminder.send_daily_reminders",

            "schedule": crontab(hour=9, minute=0)

        },

        "monthly-report": {

            "task": "jobs.monthly_report.send_monthly_report",

            "schedule": crontab(

                day_of_month=1,

                hour=9,

                minute=0

            )

        }

    }

    celery.conf.timezone = "Asia/Kolkata"

    return celery



#     @celery.task(name="jobs.daily_reminder.send_daily_reminders")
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