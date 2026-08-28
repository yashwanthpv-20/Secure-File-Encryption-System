import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "frestoxtechnologies@gmail.com"
SENDER_PASSWORD = "qvha pyrx qpcj dzhi"

def send_email(recipient_email, otp):
    """Sends OTP via email."""
    subject = "Your Secure File Access OTP"
    body = f"Your OTP for file decryption is: {otp}. It is valid for 5 minutes."

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = recipient_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, recipient_email, msg.as_string())
        return "Email sent successfully"
    except Exception as e:
        return f"Failed to send email: {str(e)}"