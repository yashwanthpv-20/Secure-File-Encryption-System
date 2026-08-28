import json
import os

EMAIL_DB = "authorized_emails.json"

def load_email_db():
    if not os.path.exists(EMAIL_DB):
        return {}

    with open(EMAIL_DB, "r") as file:
        return json.load(file)

def save_email_db(emails):
    with open(EMAIL_DB, "w") as file:
        json.dump(emails, file, indent=4)

def add_registered_email(email):
    """Adds an email to the authorized list."""
    emails = load_email_db()
    if email in emails:
        return "Email already authorized"

    emails[email] = True
    save_email_db(emails)
    return f"Email {email} authorized"

def is_email_registered(email):
    """Checks if an email is authorized."""
    emails = load_email_db()
    return email in emails