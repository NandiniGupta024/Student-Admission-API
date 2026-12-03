
from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator


class StudentCreate(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=100
    )

    email: EmailStr

    phone: str = Field(
        pattern=r"^[0-9]{10}$"
    )

    course: str = Field(
        min_length=1,
        max_length=100
    )

    year: int = Field(
        ge=1,
        le=4,
        strict=True
    )

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Name is mandatory")

        return value

    @field_validator("course")
    @classmethod
    def validate_course(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Course is mandatory")

        return value


class StudentUpdate(StudentCreate):
    pass



class StudentResponse(StudentCreate):

    id: int

    model_config = ConfigDict(from_attributes=True)
