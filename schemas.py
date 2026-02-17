from pydantic import BaseModel, EmailStr, validator
import re


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    password: str

    @validator("name")
    def validate_name(cls, v):
        if len(v.strip()) < 10:
            raise ValueError("Name must be at least 10 characters long")
        return v

    @validator("phone")
    def validate_phone(cls, v):
        if not re.fullmatch(r"\d{10}", v):
            raise ValueError("Phone must be exactly 10 digits")
        return v
