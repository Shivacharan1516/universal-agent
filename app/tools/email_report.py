import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from langchain_core.tools import tool
from app.config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD


@tool
def send_email_report(recipient: str, subject: str, body: str) -> str:
    """Send an email report to a recipient with a subject and body."""
    if not SMTP_USER or not SMTP_PASSWORD:
        return (
            "Email error: SMTP credentials are not configured in environment variables."
        )

    try:
        msg = MIMEMultipart()
        msg["From"] = SMTP_USER
        msg["To"] = recipient
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)

        return f"Email report successfully sent to {recipient}."
    except Exception as e:
        return f"Failed to send email: {e}"
