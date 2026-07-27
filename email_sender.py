import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
from contacts import contacts

# Load variables from .env
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(receiver_email, subject, body):

    try:
        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = receiver_email
        msg.set_content(body)

        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        return True

    except Exception as e:
        print("Email Error:", e)
        return False


def send_email_to_contact(contact_name, subject, body):

    receiver_email = contacts.get(contact_name.lower())

    if receiver_email is None:
        return False

    return send_email(receiver_email, subject, body)