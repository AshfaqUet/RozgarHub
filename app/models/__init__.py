# Configure relationships after all models are imported
from sqlalchemy.orm import configure_mappers

from .course import Course, CourseProgress
from .location import Location
from .otp import OTPRequest
from .review import Review
from .task import Task
from .user import User

configure_mappers()

__all__ = [
    'User',
    "Course",
    "CourseProgress",
    "OTPRequest",
    "Review",
    "Task",
    "Location"
]
