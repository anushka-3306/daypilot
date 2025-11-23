# backend/routers/adjustment_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from ..database import get_db
from .. import models
from .users import get_current_user
from ..models import User

router = APIRouter(prefix="/adjustments", tags=["Adjustments"])

def format_time(t):
    if t is None:
        return ""
    if isinstance(t, str):
        return t[:5]  # trim seconds
    return t.strftime("%H:%M")

from datetime import datetime
from zoneinfo import ZoneInfo  # built-in, works in python 3.11

@router.get("/combined-today")
def get_combined_today(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):

    # Correct Indian Standard Time
    now_ist = datetime.now(ZoneInfo("Asia/Kolkata"))

    today_str = now_ist.strftime("%A")   # Monday, Tuesday...
    today_date = now_ist.date()          # Correct India date

    tasks = db.query(models.Timetable).filter(
        models.Timetable.user_id == current_user.id,
        models.Timetable.day == today_str
    ).all()

    combined = []
    for t in tasks:
        adj = db.query(models.DailyAdjustment).filter(
            models.DailyAdjustment.user_id == current_user.id,
            models.DailyAdjustment.subject.ilike(f"%{t.subject}%"),
            models.DailyAdjustment.date == today_date
        ).first()

        reason = adj.reason if adj else ""
        if adj and getattr(adj, "new_time", None):
            reason += f" (Rescheduled to {adj.new_time})"

        combined.append({
            "subject": t.subject,
            "start_time": format_time(t.start_time),
            "end_time": format_time(t.end_time),
            "reason": reason
        })

    return {"tasks": combined}
