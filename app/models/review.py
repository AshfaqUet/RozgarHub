# 📁 Folder: rozgarhub/app/models/review.py
from sqlalchemy import Column, Integer, ForeignKey, String, DateTime
from app.models.user import Base
from datetime import datetime

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(ForeignKey("tasks.id"))
    reviewer_id = Column(ForeignKey("users.id"))
    reviewee_id = Column(ForeignKey("users.id"))
    rating = Column(Integer)
    comment = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
