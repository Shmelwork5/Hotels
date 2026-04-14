from email.message import EmailMessage
from pydantic import EmailStr

from app.config import settings


def create_booking_tempmplate_email(
    booking:dict,
    email_to:EmailStr,
):
    email = EmailMessage()
    email["subject"] = "Подтверждение бронирования"
    email["From"]= settings.SMTP_USER
    email["To"] = email_to

    email.set_content(
        f"""
        <h1>Подтверждение бронирования<h1>
        Вы забронировали отель с {booking["date_from"]} по {booking["date_to"]}
        """, subtype="html",charset="utf-8"
    )
    return email