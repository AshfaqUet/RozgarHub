# 📁 Folder: rozgarhub/app/models/task.py
from sqlalchemy import Column, Integer, String, Enum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.models.user import Base

class TaskStatus(enum.Enum):
    open = "open"
    assigned = "assigned"
    completed = "completed"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    city = Column(String)
    price = Column(Integer)
    status = Column(Enum(TaskStatus), default=TaskStatus.open)
    created_at = Column(DateTime, default=datetime.utcnow)

    posted_by_id = Column(ForeignKey("users.id"))
    assigned_to_id = Column(ForeignKey("users.id"), nullable=True)

    # relationships
    posted_by = relationship("User", foreign_keys=[posted_by_id])
    assigned_to = relationship("User", foreign_keys=[assigned_to_id])

    # new location fields
    location_from_id = Column(ForeignKey("locations.id"), nullable=False)
    location_to_id = Column(ForeignKey("locations.id"), nullable=True)

    # relationships
    location_from = relationship("Location", foreign_keys=[location_from_id])
    location_to = relationship("Location", foreign_keys=[location_to_id])

