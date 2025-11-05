# 📁 Folder: rozgarhub/app/main.py
from fastapi import FastAPI
from app.api import auth, tasks, courses, reviews

app = FastAPI(title="RozgarHub API", docs_url="/docs")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(courses.router, prefix="/courses", tags=["Courses"])
app.include_router(reviews.router, prefix="/reviews", tags=["Reviews"])

print("Ashfaqqqqqqqqqqqq")