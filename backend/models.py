from sqlalchemy import Column, Integer, String, DateTime, ForeignKey,Date,Time,Boolean
from .database import Base
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(String, nullable=False)
    dob = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    last_login = Column(DateTime, default=datetime.now,nullable=True)

    timetables = relationship("Timetable", back_populates="owner")
    settings = relationship("Settings", back_populates="user", uselist=False)

class Timetable(Base):
    __tablename__ = "timetables"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, nullable=False)
    day = Column(String, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="timetables")

class DailyAdjustment(Base):
    __tablename__ = "daily_adjustments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    subject = Column(String, nullable=False)
    reason = Column(String, nullable=False)
    suggestion = Column(String, nullable=False)
    date = Column(Date, default=datetime.now().date())
    created_at = Column(DateTime, default=datetime.now)

    user = relationship("User")


class Settings(Base):
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

   

    # 🔒 Privacy
    profile_visibility = Column(String, default="public")  # public/private
    privacy_mode = Column(Boolean, default=False)          # replaces twoFactorEnabled

    # 🔔 Notifications
    email_notifications = Column(Boolean, default=True)
    push_notifications = Column(Boolean, default=False)
    dnd_start = Column(String, default="22:00")
    dnd_end = Column(String, default="07:00")

    user = relationship("User", back_populates="settings")