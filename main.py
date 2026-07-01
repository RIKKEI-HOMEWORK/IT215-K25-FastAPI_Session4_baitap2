from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import random
app = FastAPI()
# Model nhận dữ liệu từ client
class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=15, le=60)
    phone: str
    course: str
    note: Optional[str] = Field(default=None, max_length=200)

    # Kiểm tra full_name không được chỉ chứa khoảng trắng
    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value):
        value = value.strip()

        if value == "":
            raise ValueError("Full name không được để trống")

        return value

    # Kiểm tra phone
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):

        if not value.isdigit():
            raise ValueError("Phone chỉ được chứa chữ số")

        if len(value) < 10 or len(value) > 11:
            raise ValueError("Phone phải có từ 10 đến 11 số")

        return value

    # Chuẩn hóa note
    @field_validator("note")
    @classmethod
    def validate_note(cls, value):

        if value is None:
            return value

        return value.strip().lower()


# API đăng ký học viên
@app.post("/students/register")
def register_student(student: StudentRegister):

    # Tạo mã đăng ký ngẫu nhiên
    register_id = f"STU{random.randint(10000,99999)}"

    return {
        "message": "Đăng ký học viên thành công",
        "register_id": register_id,
        "data": {
            "full_name": student.full_name.strip().title(),
            "email": student.email,
            "age": student.age,
            "phone": student.phone,
            "course": student.course.lower(),
            "note": student.note
        }
    }