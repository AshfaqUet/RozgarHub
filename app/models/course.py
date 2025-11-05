# 📁 Folder: rozgarhub/app/models/course.py
from sqlalchemy import Column, Integer, String, Enum, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import relationship
from app.models.user import Base
import enum
from datetime import datetime

class MediaType(enum.Enum):
    video = "video"
    pdf = "pdf"
    audio = "audio"

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    media_type = Column(Enum(MediaType))
    file_url = Column(String)
    category = Column(String)
    language = Column(String, default="urdu")

class CourseProgress(Base):
    __tablename__ = "course_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(ForeignKey("users.id"))
    course_id = Column(ForeignKey("courses.id"))
    completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
