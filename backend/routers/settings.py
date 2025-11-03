from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, time
from ..database import get_db
from ..models import Settings, User
from ..schemas import SettingsSchema
from .users import get_current_user
from ..routers.reminders import reschedule_user_jobs

router = APIRouter(prefix="/settings", tags=["Settings"])

# -------------------- FETCH SETTINGS --------------------
@router.get("/")
def get_settings(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    settings = db.query(Settings).filter(Settings.user_id == current_user.id).first()
    
    if not settings:
        # Create default settings if none exist
        settings = Settings(
            user_id=current_user.id,
            profile_visibility="public",
            privacy_mode=False,
            email_notifications=True,
            push_notifications=False,
            timetable_notifications=True,
            habit_notifications=True,
            daily_email_report=True,
            dnd_start="22:00",
            dnd_end="07:00",
            daily_email_time=time(21, 30),
            habit_reminder_time=time(8, 0)
        )
        db.add(settings)
        db.commit()
        db.refresh(settings)

    return {
        "profileVisibility": settings.profile_visibility,
        "privacyMode": settings.privacy_mode,
        "emailNotifications": settings.email_notifications,
        "pushNotifications": settings.push_notifications,
        "timetableNotifications": settings.timetable_notifications,
        "habitNotifications": settings.habit_notifications,
        "dailyEmailReport": settings.daily_email_report,
        "dndStart": settings.dnd_start,
        "dndEnd": settings.dnd_end,
        "dailyEmailTime": settings.daily_email_time.strftime("%H:%M") if settings.daily_email_time else None,
        "habitReminderTime": settings.habit_reminder_time.strftime("%H:%M") if settings.habit_reminder_time else None,
    }

# -------------------- UPDATE SETTINGS --------------------
@router.put("/")
def update_settings(new_settings: SettingsSchema, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    settings = db.query(Settings).filter(Settings.user_id == current_user.id).first()
    
    if not settings:
        # Create default settings if missing
        settings = Settings(user_id=current_user.id)
        db.add(settings)

    # Privacy & profile
    settings.profile_visibility = new_settings.profileVisibility
    settings.privacy_mode = new_settings.privacyMode

    # Notifications
    settings.email_notifications = new_settings.emailNotifications
    settings.push_notifications = new_settings.pushNotifications
    settings.timetable_notifications = new_settings.timetableNotifications
    settings.habit_notifications = new_settings.habitNotifications
    settings.daily_email_report = new_settings.dailyEmailReport

    # Time preferences
    if new_settings.dndStart:
        settings.dnd_start = new_settings.dndStart
    if new_settings.dndEnd:
        settings.dnd_end = new_settings.dndEnd
    if new_settings.dailyEmailTime:
        settings.daily_email_time = datetime.strptime(new_settings.dailyEmailTime, "%H:%M").time()
    if new_settings.habitReminderTime:
        settings.habit_reminder_time = datetime.strptime(new_settings.habitReminderTime, "%H:%M").time()

    db.commit()
    db.refresh(settings)

    # Reapply schedules dynamically
    reschedule_user_jobs(
        user_id=current_user.id,
        daily_email_time=settings.daily_email_time,
        habit_reminder_time=settings.habit_reminder_time
    )

    return {"message": "✅ Settings updated successfully", "settings": new_settings}
