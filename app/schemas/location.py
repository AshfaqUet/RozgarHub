from pydantic import BaseModel
from typing import Optional

class LocationCreate(BaseModel):
    name: Optional[str]
    address: str
    city: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]

class LocationOut(LocationCreate):
    id: int

    class Config:
        orm_mode = True
