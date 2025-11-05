# 📁 Folder: rozgarhub/app/models/user.py
from sqlalchemy import Column, String, Boolean, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import enum, uuid

Base = declarative_base()

class Role(enum.Enum):
    worker = "worker"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone_number = Column(String, unique=True, index=True)
    full_name = Column(String, nullable=True)
    city = Column(String, nullable=True)
    is_verified = Column(Boolean, default=False)
    role = Column(Enum(Role), default=Role.worker)
    created_at = Column(DateTime, default=datetime.utcnow)