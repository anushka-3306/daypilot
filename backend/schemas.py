from pydantic import BaseModel, EmailStr
from datetime import datetime,date,time
from typing import List, Optional,Dict

class TimetableBase(BaseModel):
    subject: str
    day: str
    start_time: time
    end_time: time

class TimetableCreate(TimetableBase):
    pass

class TimetableOut(TimetableBase):
    id: int
    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: str="student"
    dob: date

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    last_login: datetime
    class Config:
        orm_mode = True

class UserOut(UserBase):
    id: int
    timetables: List[TimetableOut] = []
    class Config:
        orm_mode = True


class GoogleEvent(BaseModel):
    id: str
    summary: Optional[str]
    start: Dict[str, str]
    end: Dict[str, str]

class ChatRequest(BaseModel):
    
    message: str
    session_id: Optional[str] = None

class AdjustmentOut(BaseModel):
    id: int
    subject: str
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    type: str  # 'task' or 'adjustment'
    reason: Optional[str] = None
    suggestion: Optional[str] = None
    date: Optional[datetime] = None
    created_at: Optional[datetime] = None

class SettingsSchema(BaseModel):
    
    profileVisibility: str = "public"
    privacyMode: bool = False
    emailNotifications: bool = True
    pushNotifications: bool = False
    dndStart: str = "22:00"
    dndEnd: str = "07:00"
