# 📁 Folder: rozgarhub/app/core/config.py
from pydantic.v1 import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:pass@localhost/rozgarhub"
    JWT_SECRET: str = "supersecret"
    TWILIO_SID: str = "your_twilio_sid"
    TWILIO_TOKEN: str = "your_twilio_auth_token"
    TWILIO_FROM: str = "+1234567890"

settings = Settings()