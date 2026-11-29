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