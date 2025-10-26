from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    name: str = Field(max_length=100)

class UserInDB(BaseModel):
    id: int
    email: str
    password_hash: str
    api_key: str
    plan_level: str = "free"
    is_supporter: int = 0
    max_sites: int = 3
    created_at: Optional[datetime] = None

class UserResponse(BaseModel):
    id: int
    email: str
    api_key: str
    plan_level: str
    max_sites: int = 3  # Default value
    created_at: Optional[datetime] = None  # Optional field