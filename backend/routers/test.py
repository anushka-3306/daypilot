from fastapi import APIRouter
from .reminders import morning_habit_kickoff, four_hour_followups, send_daily_reports, check_timetable_reminders

router = APIRouter(prefix="/test", tags=["Testing"])

@router.post("/morning-habit")
def trigger_morning_habit():
    morning_habit_kickoff()
    return {"status": "morning_habit_kickoff triggered"}

@router.post("/habit-followup")
def trigger_followup():
    four_hour_followups()
    return {"status": "four_hour_followups triggered"}

@router.post("/daily-report")
def trigger_daily_report():
    send_daily_reports()
    return {"status": "send_daily_reports triggered"}

@router.post("/timetable-push")  # new endpoint
def trigger_timetable_push():
    check_timetable_reminders()
    return {"status": "check_timetable_reminders triggered"}
