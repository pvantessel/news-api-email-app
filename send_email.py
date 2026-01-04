import smtplib, ssl
from email.message import EmailMessage

def send_email(subject, body):
    host = "smtp.gmail.com"
    port = 465

    username = "pvantessel@gmail.com"
    password = "nvriuzxfauippkqh"
    receiver = "pvantessel@gmail.com"

    msg = EmailMessage()
    msg["From"] = username
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.set_content(body)  # UTF-8 automatisch geregeld

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.send_message(msg)

