from flask_mail import Mail, Message

mail = Mail()

def send_email(subject, recipients, body=None, html=None):

    msg = Message(

        subject=subject,

        recipients=recipients

    )

    if body:

        msg.body = body

    if html:

        msg.html = html

    mail.send(msg)