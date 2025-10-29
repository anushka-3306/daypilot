

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..database import get_db
from .users import get_current_user
from ..schemas import SettingsSchema
from ..models import User,Settings
router = APIRouter(prefix="/settings", tags=["Settings"])



@router.get("/")
def get_settings(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    settings = db.query(Settings).filter(Settings.user_id == current_user.id).first()
    if not settings:
        settings = Settings(user_id=current_user.id)
        db.add(settings)
        db.commit()
        db.refresh(settings)

    return {
       
        "profileVisibility": settings.profile_visibility,
        "privacyMode": settings.privacy_mode,
        "emailNotifications": settings.email_notifications,
        "pushNotifications": settings.push_notifications,
        "dndStart": settings.dnd_start,
        "dndEnd": settings.dnd_end,
    }


@router.post("/")
def update_settings(new_settings: SettingsSchema, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    settings = db.query(Settings).filter(Settings.user_id == current_user.id).first()
    if not settings:
        settings = Settings(user_id=current_user.id)
        db.add(settings)

    
    settings.profile_visibility = new_settings.profileVisibility
    settings.privacy_mode = new_settings.privacyMode
    settings.email_notifications = new_settings.emailNotifications
    settings.push_notifications = new_settings.pushNotifications
    settings.dnd_start = new_settings.dndStart
    settings.dnd_end = new_settings.dndEnd

    db.commit()
    db.refresh(settings)
    return {"message": "✅ Settings updated successfully", "settings": new_settings}