from datetime import date, datetime 
from typing import Literal 

from pydantic import BaseModel, ConfigDict, EmailStr, Field
Status = Literal["todo", "in_progress", "done"]

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: Status = "todo"
    due_date: date | None = None

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: Status | None = None
    due_date: date | None = None

class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    description: str | None
    status: Status 
    due_date: date | None
    created_at: datetime 

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: EmailStr
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"