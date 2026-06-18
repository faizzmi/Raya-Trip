from pydantic import BaseModel, field_validator
from typing import Literal
import re

class UserRegister(BaseModel):
    name: str
    phone: str
    password: str
    role: Literal["organiser", "jemaah", "host"]
    address: str | None = None
    lat: float | None = None
    lng: float | None = None

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        digits = re.sub(r"\D", "", v)
        if len(digits) < 10 or len(digits) > 12:
            raise ValueError("Nombor telefon tidak sah / Invalid phone number")
        return digits

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("Kata laluan minimum 6 aksara / Password minimum 6 characters")
        return v

class UserLogin(BaseModel):
    phone: str
    password: str

class UserResponse(BaseModel):
    user_id: str
    name: str
    phone: str
    role: str
    group_id: str | None = None

class AuthResponse(BaseModel):
    success: bool
    message: str
    data: dict | None = None