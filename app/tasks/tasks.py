from app.config import settings
from app.tasks.celery_app import celery
from PIL import Image
from pathlib import Path
from pydantic import EmailStr
import smtplib


from app.tasks.email_templates import create_booking_tempmplate_email


@celery.task
def process_pic(path:str):

    im_path = Path(path)
    img = Image.open(im_path)
    img_resized_1000_500 = img.resize((1000,500))
    img_resized_200_100=img.resize((200,100))
    img_resized_200_100.save(f"app/static/images/resized_200_100{im_path.name}")
    img_resized_1000_500.save(f"app/static/images/resized_1000_500{im_path.name}")


@celery.task
def send_booking_email(email_to:EmailStr, booking:dict):
    msg_content = create_booking_tempmplate_email(booking, email_to)
    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as s:
        s.ehlo()  # Приветствие
        s.starttls()  # Включаем TLS шифрование
        s.ehlo()  # Повторное приветствие после TLS
        s.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        s.send_message(msg_content)
