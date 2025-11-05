# 📁 Folder: rozgarhub/app/api/reviews.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.review import Review
from app.db.session import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def leave_review(task_id: int, reviewer_id: int, reviewee_id: int, rating: int, comment: str, db: Session = Depends(get_db)):
    review = Review(
        task_id=task_id,
        reviewer_id=reviewer_id,
        reviewee_id=reviewee_id,
        rating=rating,
        comment=comment
    )
    db.add(review)
    db.commit()
    return {"msg": "Review submitted"}
