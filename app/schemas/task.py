from pydantic import BaseModel
from typing import Optional
from app.schemas.location import LocationOut, LocationCreate

class TaskCreate(BaseModel):
    title: str
    description: Optional[str]
    city: Optional[str]
    price: int
    location_from: LocationCreate
    location_to: Optional[LocationCreate] = None

class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    city: Optional[str]
    price: int
    status: str
    location_from: LocationOut
    location_to: Optional[LocationOut]

    class Config:
        orm_mode = True
