import smtplib
from email.mime.text import MIMEText

def send_email(subject, body, sender, password, receiver):
    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = sender
        msg["To"] = receiver

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()

        print("✅ Email sent")

    except Exception as e:
        print("❌ Email error:", e)