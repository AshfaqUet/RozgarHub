from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.schemas.task import TaskCreate, TaskOut
from app.schemas.location import LocationCreate
from app.models.task import Task, TaskStatus
from app.models.user import User
from app.models.location import Location
from app.db.session import SessionLocal
from fastapi.security import OAuth2PasswordBearer

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Dummy admin check until JWT decoding is fully integrated
def require_admin(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user or user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

def create_location(location_data: LocationCreate, db: Session) -> Location:
    location = Location(**location_data.dict())
    db.add(location)
    db.flush()  # ensures location.id is generated without full commit
    return location

@router.post("/", response_model=TaskOut)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    location_from = create_location(task.location_from, db)
    location_to = None
    if task.location_to:
        location_to = create_location(task.location_to, db)

    db_task = Task(
        title=task.title,
        description=task.description,
        city=task.city,
        price=task.price,
        location_from_id=location_from.id,
        location_to_id=location_to.id if location_to else None,
        posted_by_id=1  # Replace with actual user ID in production
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@router.get("/", response_model=List[TaskOut])
def list_tasks(city: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Task).filter(Task.status == TaskStatus.open)
    if city:
        query = query.filter(Task.city == city)
    return query.all()

@router.post("/{task_id}/assign")
def assign_task(task_id: int, user_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task or task.status != TaskStatus.open:
        raise HTTPException(status_code=404, detail="Task not available")

    task.assigned_to_id = user_id
    task.status = TaskStatus.assigned
    db.commit()
    return {"msg": "Task assigned"}

@router.post("/{task_id}/complete")
def complete_task(task_id: int, admin_id: int, db: Session = Depends(get_db)):
    require_admin(admin_id, db)
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.status = TaskStatus.completed
    db.commit()
    return {"msg": "Task marked as completed"}

@router.delete("/{task_id}")
def delete_task(task_id: int, admin_id: int, db: Session = Depends(get_db)):
    require_admin(admin_id, db)
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"msg": "Task deleted successfully"}
