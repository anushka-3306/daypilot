import os
import json
from datetime import datetime, date
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from groq import Groq
from redis import Redis
from . import models

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Connect to Redis
redis_client = Redis(host='localhost', port=6379, db=0, decode_responses=True)

def get_session_history(user_id: int, session_id: str):
    """Fetch chat history from Redis for a specific user"""
    key = f"chat:{user_id}:{session_id}"
    history_json = redis_client.get(key)
    if history_json:
        return json.loads(history_json)
    return []

def save_session_history(user_id: int, session_id: str, history: list):
    """Save chat history to Redis with expiration of 1 day for a specific user"""
    key = f"chat:{user_id}:{session_id}"
    redis_client.setex(key, 86400, json.dumps(history))  # 86400 sec = 1 day


def process_chat_message(db: Session, user_id: int, message: str, session_id: str = None):
    if not session_id:
        session_id = f"default"

    # Load previous messages
    chat_history = get_session_history(user_id, session_id)
    # Add starter message if new session
    if not chat_history:
        chat_history.append({"role": "assistant", "content": "Hi! I’m DayPilot, your smart academic assistant. 💡 I can help with your schedule or answer general questions."})

    # ---------- Fetch today's schedule ----------
    today_str = date.today().strftime("%A")
    todays_tasks = db.query(models.Timetable).filter(
        models.Timetable.user_id == user_id,
        models.Timetable.day == today_str
    ).all()
    todays_adjustments = db.query(models.DailyAdjustment).filter(
        models.DailyAdjustment.user_id == user_id,
        models.DailyAdjustment.date == date.today()
    ).all()

    schedule_summary = ""
    for t in todays_tasks:
        adj = next((a for a in todays_adjustments if t.subject.lower() in a.subject.lower()), None)
        if adj:
            schedule_summary += f"- {t.subject} ({t.start_time}-{t.end_time}) - {adj.reason}\n"
        else:
            schedule_summary += f"- {t.subject} ({t.start_time}-{t.end_time})\n"
    if not schedule_summary:
        schedule_summary = "No tasks scheduled for today."

    # ---------- System prompt ----------
    system_prompt = f"""
    You are DayPilot, a friendly and smart academic assistant.
    The user's schedule for today:
    {schedule_summary}

    You should:
    1. Answer general knowledge questions like ChatGPT.
    2. Understand the conversation context and respond naturally to yes/no or follow-ups.
    3. Advise on cancelled/rescheduled tasks or suggest productive/relaxing activities.
    """

    messages = [{"role": "system", "content": system_prompt}] + chat_history + [{"role": "user", "content": message}]

    # ---------- Generate AI reply ----------
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    reply = response.choices[0].message.content.strip()

    # ---------- Detect schedule adjustment ----------
    classification = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "Does this message indicate a schedule adjustment (cancelled/rescheduled lecture or health issue)? Answer only 'yes' or 'no'."},
            {"role": "user", "content": message}
        ]
    )
    is_adjustment = classification.choices[0].message.content.lower().strip() == "yes"

    if is_adjustment:
        task_analysis = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": (
                    "Extract the subject, time (if mentioned), and reason for the adjustment. "
                    "Reply strictly in JSON like: "
                    '{"subject": "WPC", "day": "today", "time": "10-12", "reason": "Lecture cancelled"}'
                )},
                {"role": "user", "content": message}
            ]
        )
        try:
            info = json.loads(task_analysis.choices[0].message.content)
            subject = info.get("subject", "Adjustment")
            reason = info.get("reason", "Schedule adjustment")
        except Exception:
            subject = "Adjustment"
            reason = "Schedule adjustment"

        adjustment = models.DailyAdjustment(
            user_id=user_id,
            subject=subject,
            reason=reason,
            suggestion=reply,
            date=date.today(),
            created_at=datetime.now()
        )
        db.add(adjustment)
        db.commit()

    # ---------- Save message to Redis ----------
    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": reply})
    save_session_history(user_id, session_id, chat_history)

    return {"reply": reply, "session_id": session_id}