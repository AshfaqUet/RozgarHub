# 📁 Folder: rozgarhub/app/models/location.py
from sqlalchemy import Column, Integer, String, Float
from app.models.user import Base

class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=True)  # optional human-friendly name
    address = Column(String, nullable=False)
    city = Column(String, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
