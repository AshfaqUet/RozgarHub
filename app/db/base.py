from app.models.user import User, Base
from app.models.otp import OTPRequest
from app.models.task import Task
from app.models.course import Course, CourseProgress
# ...plus any others

def init_db():
    from app.db.session import engine
    import app.models.user, app.models.otp, app.models.task, app.models.course
    Base.metadata.create_all(bind=engine)
