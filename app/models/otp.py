# 📁 Folder: rozgarhub/app/models/otp.py
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from app.models.user import Base
from datetime import datetime, timedelta

class OTPRequest(Base):
    __tablename__ = "otp_requests"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String, index=True)
    otp_code = Column(String)
    expires_at = Column(DateTime, default=lambda: datetime.utcnow() + timedelta(minutes=5))
    used = Column(Boolean, default=False)