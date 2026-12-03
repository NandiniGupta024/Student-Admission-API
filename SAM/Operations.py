
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from models import Student


# 1. Create a new student
def create_student(db: Session, student_data):

    try:
        new_student = Student(
            **student_data.model_dump()
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student

    except IntegrityError as error:
        db.rollback()
        raise ValueError("Email already registered") from error


# 2. Retrieve all students
def get_students(db: Session):

    return db.query(Student).order_by(Student.id).all()


# 3. Retrieve a student by ID
def get_student(db: Session, student_id: int):

    return db.query(Student).filter(
        Student.id == student_id
    ).first()


# 4. Update an existing student
def update_student(db: Session, student_id: int, student_data):

    student = get_student(db, student_id)

    if student is None:
        return None

    update_data = student_data.model_dump(exclude_unset=True)

    try:
        for field, value in update_data.items():
            setattr(student, field, value)

        db.commit()
        db.refresh(student)

        return student

    except IntegrityError as error:
        db.rollback()
        raise ValueError("Email already registered with another student") from error


# 5. Delete a student
def delete_student(db: Session, student_id: int):

    student = get_student(db, student_id)

    if student is None:
        return False

    try:
        db.delete(student)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise


# 6. Retrieve student statistics
def get_statistics(db: Session):

    total_students = db.query(
        func.count(Student.id)
    ).scalar() or 0

    course_statistics = db.query(
        Student.course,
        func.count(Student.id)
    ).group_by(Student.course).order_by(Student.course).all()

    year_statistics = db.query(
        Student.year,
        func.count(Student.id)
    ).group_by(Student.year).order_by(Student.year).all()

    return {
        "total_students": total_students,

        "students_by_course": {
            course: count
            for course, count in course_statistics
        },

        "students_by_year": {
            f"Year {year}": count
            for year, count in year_statistics
        }
    }
