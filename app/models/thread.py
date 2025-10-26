from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class ThreadCreate(BaseModel):
    thread_id: str = Field(max_length=100)
    page_title: Optional[str] = None
    page_url: Optional[str] = None

class ThreadInDB(BaseModel):
    id: int
    external_page_id: str = Field(alias="thread_id")
    usuario_proprietario_id: int = Field(alias="user_id")
    title: Optional[str] = Field(alias="page_title")
    url: Optional[str] = Field(alias="page_url")
    is_active: int = 1
    moderation_enabled: int = 1
    created_at: datetime

class ThreadStatus(BaseModel):
    exists: bool
    is_active: bool
    moderation_enabled: bool
    owner_plan: str
    comment_count: int