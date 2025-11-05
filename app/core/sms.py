# 📁 Folder: rozgarhub/app/core/sms.py
from twilio.rest import Client
from app.core.config import settings

def send_sms(to: str, body: str):
    client = Client(settings.TWILIO_SID, settings.TWILIO_TOKEN)
    return client.messages.create(
        to=to,
        from_=settings.TWILIO_FROM,
        body=body
    )
