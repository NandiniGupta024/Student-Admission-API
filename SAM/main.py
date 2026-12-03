
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, engine
from models import Student
from routers import students


# Application startup and shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables if they do not exist
    Base.metadata.create_all(bind=engine)

    yield

    # Application shutdown
    engine.dispose()


# Initialize FastAPI application
app = FastAPI(
    title="Student Admission Management API",
    description=(
        "A REST API for managing student admission records "
        "using FastAPI, SQLAlchemy, and SQLite."
    ),
    version="1.0.0",
    lifespan=lifespan
)


# Register student routes
app.include_router(students.router)


# Root endpoint
@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Student Admission Management API",
        "status": "Application is running successfully"
    }
