
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentUpdate, StudentResponse
import Operations


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. CREATE STUDENT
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
        result = Operations.create_student(db, student)
        return result

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )


# 2. GET ALL STUDENTS
@router.get(
    "/",
    response_model=list[StudentResponse]
)
def get_all_students(
    db: Session = Depends(get_db)
):

    return Operations.get_students(db)

# 6. BONUS: STUDENT STATISTICS
@router.get("/statistics")
def student_statistics(
    db: Session = Depends(get_db)
):

    return Operations.get_statistics(db)


# 3. GET STUDENT BY ID
@router.get(
    "/{student_id}",
    response_model=StudentResponse
)
def get_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = Operations.get_student(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 4. UPDATE STUDENT
@router.put(
    "/{student_id}",
    response_model=StudentResponse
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
                status_code=404,
                detail="Student not found"
            )

        return updated_student

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )


# 5. DELETE STUDENT
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    result = Operations.delete_student(db, student_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return None



