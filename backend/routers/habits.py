from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo   # <-- Important!
from typing import List

from .. import models, schemas
from ..database import get_db
from .users import get_current_user

router = APIRouter(prefix="/habits", tags=["Habits"])

# ---------------- Helper ----------------
def today_ist():
    """Return today's date in IST (Asia/Kolkata)."""
    return datetime.now(ZoneInfo("Asia/Kolkata")).date()


# ---------------- HABIT CRUD ----------------

@router.get("/", response_model=List[schemas.HabitOut])
def get_all_habits(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(models.Habit).filter(models.Habit.user_id == user.id).all()


@router.post("/", response_model=schemas.HabitOut)
def create_habit(
    habit_data: schemas.HabitCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    habit = models.Habit(
        user_id=user.id,
        name=habit_data.name,
        is_active=habit_data.is_active
    )
    db.add(habit)
    db.commit()
    db.refresh(habit)
    return habit


# ---------------- WEEKLY HABITS ----------------

@router.get("/weekly", response_model=List[schemas.HabitWeekView])
def get_weekly_habits(db: Session = Depends(get_db), user=Depends(get_current_user)):

    today = today_ist()
    start_week = today - timedelta(days=today.weekday())      # Monday
    end_week = start_week + timedelta(days=6)                 # Sunday

    habits = (
        db.query(models.Habit)
        .filter(
            models.Habit.user_id == user.id,
            models.Habit.is_active == True
        ).all()
    )

    result = []
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    for h in habits:
        logs = (
            db.query(models.HabitLog)
            .filter(
                models.HabitLog.habit_id == h.id,
                models.HabitLog.date.between(start_week, end_week)
            ).all()
        )

        week_data = {name: False for name in day_names}

        for log in logs:
            idx = log.date.weekday()     # 0=Mon
            week_data[day_names[idx]] = log.is_completed

        result.append({
            "id": h.id,
            "name": h.name,
            "week": week_data
        })

    return result


# ---------------- MARK / UNMARK HABIT ----------------

@router.post("/mark")
def mark_habit(
    log_data: schemas.HabitLogCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    habit = db.query(models.Habit).filter(
        models.Habit.id == log_data.habit_id,
        models.Habit.user_id == user.id
    ).first()

    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    # Ensure date is in IST
    log_date = log_data.date

    log = (
        db.query(models.HabitLog)
        .filter(
            models.HabitLog.habit_id == log_data.habit_id,
            models.HabitLog.date == log_date
        ).first()
    )

    if not log:
        log = models.HabitLog(
            habit_id=log_data.habit_id,
            date=log_date,
            is_completed=log_data.is_completed
        )
        db.add(log)
    else:
        log.is_completed = log_data.is_completed

    db.commit()
    return {"message": "Habit status updated successfully"}


# ---------------- DELETE HABIT ----------------

@router.delete("/{habit_id}")
def delete_habit(
    habit_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    habit = db.query(models.Habit).filter(
        models.Habit.id == habit_id,
        models.Habit.user_id == user.id
    ).first()

    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    db.delete(habit)
    db.commit()
    return {"message": "Habit deleted successfully"}


# ---------------- ANALYTICS ----------------

@router.get("/analytics", response_model=schemas.HabitAnalyticsOut)
def get_habit_analytics(db: Session = Depends(get_db), user=Depends(get_current_user)):

    today = today_ist()
    start_week = today - timedelta(days=today.weekday())

    habits = db.query(models.Habit).filter(models.Habit.user_id == user.id).all()
    total_habits = len(habits)

    completed_today = (
        db.query(models.HabitLog)
        .join(models.Habit)
        .filter(
            models.Habit.user_id == user.id,
            models.HabitLog.date == today,
            models.HabitLog.is_completed == True
        ).count()
    )

    week_logs = (
        db.query(models.HabitLog)
        .join(models.Habit)
        .filter(
            models.Habit.user_id == user.id,
            models.HabitLog.date >= start_week,
            models.HabitLog.date <= start_week + timedelta(days=6)
        ).all()
    )

    total_week = len(week_logs)
    completed_week = sum(1 for l in week_logs if l.is_completed)
    weekly_completion_rate = (completed_week / total_week * 100) if total_week > 0 else 0

    # streaks
    streaks = {}
    for h in habits:
        logs = (
            db.query(models.HabitLog)
            .filter(models.HabitLog.habit_id == h.id)
            .order_by(models.HabitLog.date.desc())
            .limit(7)
            .all()
        )

        streak = 0
        for log in logs:
            if log.is_completed:
                streak += 1
            else:
                break
        streaks[h.name] = streak

    return schemas.HabitAnalyticsOut(
        total_habits=total_habits,
        completed_today=completed_today,
        weekly_completion_rate=weekly_completion_rate,
        streaks=streaks
    )
