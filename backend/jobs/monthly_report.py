from datetime import datetime

from celery_config import celery
from models import Company, PlacementDrive, Student, Application, User
from services.mail_services import send_email

@celery.task(name="jobs.monthly_report.send_monthly_report")
def send_monthly_report():

    print("Generating Monthly Report")
    total_students = Student.query.count()

    total_companies = Company.query.count()

    approved_companies = Company.query.filter_by(approval_status="Approved").count()
        
    total_drives = PlacementDrive.query.count()

    approved_drives = PlacementDrive.query.filter_by(status="Approved").count()

    total_applications = Application.query.count()
        
    selected_students = Application.query.filter_by(status="Selected").count()

    interview_scheduled = Application.query.filter_by(status="Interview Scheduled").count()
        
    rejected_applications = Application.query.filter_by(status="Rejected").count()
        
    month = datetime.now().strftime("%B %Y")

    admin = User.query.filter_by(role="admin").first()
    if admin is None:
        print("No admin user found. Skipping Monthly Report.")
        return

    html = f"""
    <html>

    <body style="font-family:Arial;">

        <h2>Placement Portal Monthly Report</h2>
        <h4>{month}</h4>
        <table border="1" cellpadding="8" cellspacing="0">

            <tr>

                <th>Metric</th>
                <th>Count</th>

            </tr>
            <tr>

                <td>Total Students</td>
                <td>{total_students}</td>

            </tr>
            <tr>

                <td>Total Companies</td>
                <td>{total_companies}</td>

            </tr>
            <tr>

                <td>Approved Companies</td>
                <td>{approved_companies}</td>

            </tr>
            <tr>

                <td>Total Drives</td>
                <td>{total_drives}</td>

            </tr>
            <tr>

                <td>Approved Drives</td>
                <td>{approved_drives}</td>

            </tr>
            <tr>

                <td>Total Applications</td>
                <td>{total_applications}</td>

            </tr>
            <tr>

                <td>Selected Students</td>

                <td>{selected_students}</td>

            </tr>
            <tr>

                <td>Interview Scheduled</td>

                <td>{interview_scheduled}</td>

            </tr>
            <tr>

                <td>Rejected Applications</td>

                <td>{rejected_applications}</td>

            </tr>

        </table>

        <br>

        <p>
        This report was generated automatically by the Placement Portal.
        </p>

    </body>

    </html>
    """
    send_email(

        subject=f"Placement Portal Monthly Report - {month}",

        recipients=[admin.email],

        html=html

    )

    print("Monthly Report Sent")