
from fastapi import FastAPI

from database import Base, engine
from models import Student
from routers import students


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Student Admission Management API",
    description="REST API for managing student admission records using FastAPI and SQLite",
    version="1.0.0"
)


app.include_router(students.router)



@app.get("/")
def home():
    return {
        "message": "Welcome to Student Admission Management API",
        "status": "Application is running successfully"
    }
