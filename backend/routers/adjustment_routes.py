# backend/routers/adjustment_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from ..database import get_db
from .. import models

router = APIRouter(prefix="/adjustments", tags=["Adjustments"])

def format_time(t):
    if t is None:
        return ""
    if isinstance(t, str):
        return t[:5]  # trim seconds if string
    return t.strftime("%H:%M")

@router.get("/combined-today")
def get_combined_today(db: Session = Depends(get_db), user_id: int = 1):
    today_str = date.today().strftime("%A")

    # Fetch today's timetable
    todays_tasks = db.query(models.Timetable).filter(
        models.Timetable.user_id == user_id,
        models.Timetable.day == today_str
    ).all()

    combined = []

    for t in todays_tasks:
        # Check if an adjustment exists for this subject today
        adj = db.query(models.DailyAdjustment).filter(
            models.DailyAdjustment.user_id == user_id,
            models.DailyAdjustment.subject.ilike(f"%{t.subject}%"),
            models.DailyAdjustment.date == date.today()
        ).first()

        task_entry = {
            "subject": t.subject,
            "start_time": format_time(t.start_time),
            "end_time": format_time(t.end_time),
            "reason": adj.reason if adj else ""
        }

        combined.append(task_entry)

    return {"tasks": combined}
