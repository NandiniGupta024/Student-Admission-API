
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from models import Student


def create_student(db: Session, student_data):

    existing_student = db.query(Student).filter(
        Student.email == student_data.email
    ).first()

    if existing_student:
        raise ValueError("Email already registered")

    try:
        new_student = Student(
            **student_data.model_dump()
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student

    except IntegrityError:
        db.rollback()
        raise ValueError("Email already registered")


def get_students(db: Session):

    students = db.query(Student).all()

    return students


def get_student(db: Session, student_id: int):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    return student


def update_student(db: Session, student_id: int, student_data):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        return None

    existing_student = db.query(Student).filter(
        Student.email == student_data.email,
        Student.id != student_id
    ).first()

    if existing_student:
        raise ValueError("Email already registered with another student")

    try:
        update_data = student_data.model_dump()

        for key, value in update_data.items():
            setattr(student, key, value)

        db.commit()
        db.refresh(student)

        return student

    except IntegrityError:
        db.rollback()
        raise ValueError("Email already registered")


def delete_student(db: Session, student_id: int):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        return False

    db.delete(student)
    db.commit()

    return True


def get_statistics(db: Session):

    total_students = db.query(
        func.count(Student.id)
    ).scalar()

    course_statistics = db.query(
        Student.course,
        func.count(Student.id)
    ).group_by(Student.course).all()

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
