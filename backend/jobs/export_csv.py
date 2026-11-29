import csv
import os
from datetime import datetime
from celery_config import celery
from database import db
from models import Student, Application


@celery.task
def export_student_applications(student_id):

    student = Student.query.get(student_id)
    if student is None:
        return None

    export_folder = os.path.join(os.path.dirname(__file__),"..", "exports")
    os.makedirs(export_folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = (f"student_{student.id}_applications_{timestamp}.csv")
        
    filepath = os.path.join(export_folder, filename)

    applications = Application.query.filter_by(student_id=student.id ).all()
        
    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([
            "Student ID",
            "Student Name",
            "Company",
            "Drive Title",
            "Application Status",
            "Interview Date",
            "Interview Time",
            "Drive Status",
            "Applied Date"
        ])

        for app in applications:

            writer.writerow([

                student.id,
                student.name,
                app.placement_drive.company.company_name,
                app.placement_drive.title,
                app.status,
                app.interview_date.strftime("%Y-%m-%d")
                    if app.interview_date else "",
                app.interview_time.strftime("%H:%M")
                    if app.interview_time else "",

                app.placement_drive.drive_status,
                app.application_date.strftime("%Y-%m-%d")

            ])
    
    print(f"CSV Export Completed : {filename}")
    return filename