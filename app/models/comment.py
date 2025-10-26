from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List

class CommentCreate(BaseModel):
    thread_id: str = Field(max_length=100)
    author_name: str = Field(max_length=100)
    author_email: EmailStr
    content: str = Field(max_length=5000)
    parent_id: Optional[int] = None

class CommentInDB(BaseModel):
    id: int
    thread_referencia_id: int
    parent_referencia_id: Optional[int] = None
    author_name: str
    author_email: str
    content: str
    is_approved: int = 0
    created_at: datetime

class CommentPublic(BaseModel):
    id: int
    author_name: str
    content: str
    created_at: datetime
    replies: List['CommentPublic'] = []