import smtplib
from email.mime.text import MIMEText

def send_alert_email(subject, message):
    smtp_server = "smtp.gmail.com"
    smtp_port = 587

    alert_email = "vinodr0105@gmail.com"
    alert_password = "tmlcwzqyqisdsrhd"

    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = alert_email
    msg["To"] = "vinodr0105@gmail.com"

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(alert_email, alert_password)
        server.sendmail(alert_email, msg["To"], msg.as_string())

    print("Alert email sent.")
