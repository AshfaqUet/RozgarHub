# 📁 Folder: rozgarhub/app/api/courses.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.course import Course
from app.schemas.course import CourseOut
from app.db.session import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[CourseOut])
def list_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()
