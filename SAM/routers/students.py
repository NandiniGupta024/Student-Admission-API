
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentUpdate, StudentResponse
import Operations


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. Create a new student
@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    try:
        return Operations.create_student(db, student)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error


# 2. Retrieve all students
@router.get(
    "/",
    response_model=list[StudentResponse],
    status_code=status.HTTP_200_OK
)
def get_all_students(
    db: Session = Depends(get_db)
):
    return Operations.get_students(db)


# 3. Retrieve student statistics
@router.get(
    "/statistics",
    status_code=status.HTTP_200_OK
)
def get_student_statistics(
    db: Session = Depends(get_db)
):
    return Operations.get_statistics(db)


# 4. Retrieve a student by ID
@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK
)
def get_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = Operations.get_student(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student


# 5. Update an existing student
@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK
)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated_student = Operations.update_student(
            db,
            student_id,
            student
        )

        if updated_student is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )

        return updated_student

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error


# 6. Delete a student
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    deleted = Operations.delete_student(db, student_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return None
