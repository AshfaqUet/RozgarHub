# 📁 Folder: rozgarhub/app/api/auth.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.auth import SendOTPRequest, VerifyOTPRequest, TokenResponse
from app.models.user import User
from app.models.otp import OTPRequest
from app.db.session import SessionLocal
from app.core.jwt import create_access_token
from app.core.sms import send_sms
import random, datetime

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/send-otp")
async def send_otp(data: SendOTPRequest, db: Session = Depends(get_db)):
    otp_code = str(random.randint(100000, 999999))
    # send_sms(data.phone_number, f"Your RozgarHub OTP is {otp_code}")

    otp = OTPRequest(phone_number=data.phone_number, otp_code=otp_code)
    db.add(otp)
    db.commit()
    return {"msg": "OTP sent successfully"}

@router.post("/verify-otp", response_model=TokenResponse)
def verify_otp(data: VerifyOTPRequest, db: Session = Depends(get_db)):
    otp = db.query(OTPRequest).filter_by(phone_number=data.phone_number, otp_code=data.otp_code, used=False).first()
    if not otp or otp.expires_at < datetime.datetime.utcnow():
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")

    otp.used = True
    db.commit()

    user = db.query(User).filter_by(phone_number=data.phone_number).first()
    if not user:
        user = User(phone_number=data.phone_number)
        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token}