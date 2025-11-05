# 📁 Folder: rozgarhub/app/schemas/course.py
from pydantic import BaseModel
from typing import Optional

class CourseOut(BaseModel):
    id: int
    title: str
    description: str
    media_type: str
    file_url: str
    category: str
    language: str

    class Config:
        orm_mode = True