from pydantic import BaseModel
from datetime import datetime

class UserBase(BaseModel):
    email: str
    full_name: str
    role: str
    dob: datetime

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    last_login: datetime
    class Config:
        orm_mode = True
