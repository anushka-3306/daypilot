import os
import json
from datetime import datetime, date
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from groq import Groq
from redis import Redis
from . import models
from urllib.parse import urlparse
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
from zoneinfo import ZoneInfo
# Redis for chat memory
url = os.getenv("REDIS_URL")
p = urlparse(url)

redis_client = Redis(
    host=p.hostname,
    port=p.port,
    username=p.username,
    password=p.password,
    ssl=True,
    ssl_cert_reqs=None,
    decode_responses=True
)

IST = ZoneInfo("Asia/Kolkata")
print("🤖 CHATBOT SERVICE REDIS URL:", os.getenv("REDIS_URL"))
print("🤖 CHATBOT USING SSL:", True)



def format_time_12h(time_str):
    """
    Convert 'HH:MM:SS' or 'HH:MM' to 'h:mm a.m./p.m.' format.
    """
    if not time_str:
        return ""
    try:
        # Handle 'HH:MM:SS' or 'HH:MM'
        fmt = "%H:%M:%S" if len(time_str.split(":")) == 3 else "%H:%M"
        t = datetime.strptime(time_str, fmt)
        return t.strftime("%I:%M %p").lstrip("0").replace("AM", "a.m.").replace("PM", "p.m.")
    except Exception:
        return time_str
    
# ------------------ REDIS HELPERS ------------------
def get_session_history(user_id: int, session_id: str):
    key = f"chat:{user_id}:{session_id}"
    history_json = redis_client.get(key)
    if history_json:
        return json.loads(history_json)
    return []

def save_session_history(user_id: int, session_id: str, history: list):
    key = f"chat:{user_id}:{session_id}"
    redis_client.setex(key, 86400, json.dumps(history))


# ------------------ CHATBOT CORE ------------------
def process_chat_message(db: Session, user_id: int, message: str, session_id: str = None):
    if not session_id:
        session_id = f"default_{user_id}"

    chat_history = get_session_history(user_id, session_id)
    if not chat_history:
        chat_history.append({
            "role": "assistant",
            "content": "Hi! I’m DayPilot, your smart academic assistant. 💡 How can I help you today?"
        })

    # ---------- Fetch today’s schedule ----------
    today_str =  datetime.now(IST).strftime("%A")
    todays_tasks = db.query(models.Timetable).filter(
        models.Timetable.user_id == user_id,
        models.Timetable.day == today_str
    ).all()
    todays_adjustments = db.query(models.DailyAdjustment).filter(
        models.DailyAdjustment.user_id == user_id,
        models.DailyAdjustment.date ==  datetime.now(IST).date()
    ).all()

    schedule_summary = ""
    for t in todays_tasks:
        start_12h = format_time_12h(str(t.start_time))
        end_12h = format_time_12h(str(t.end_time))
        adj = next((a for a in todays_adjustments if t.subject.lower() in a.subject.lower()), None)
        if adj:
            schedule_summary += f"- **{t.subject}** ({start_12h}–{end_12h}) - {adj.reason}\n"
        else:
            schedule_summary += f"- **{t.subject}** ({start_12h}–{end_12h})\n"
    if not schedule_summary:
        schedule_summary = "No tasks scheduled for today."

    # ---------- User habits ----------
    user_habits = db.query(models.Habit).filter(models.Habit.user_id == user_id).all()
    habit_summary = ", ".join([h.name for h in user_habits]) if user_habits else "No habits set."

    # ---------- System prompt ----------
    system_prompt = f"""
            You are **DayPilot**, a friendly and smart academic assistant. 💡  
            Always reply in a clear, structured, and conversational tone using **markdown formatting** and **appropriate emojis**.
            

            🗓️ Today's schedule:
            {schedule_summary}

            🏃‍♂️ User habits:
            {habit_summary}

            Your capabilities:
            1. 💬 Answer general questions like ChatGPT.
            2. 🕒 Manage schedule — detect cancel, reschedule, or edit requests.
            3. 📅 Mention updated schedule details clearly.
            4. ✨ Always make replies visually neat (bold headings, bullet points, emojis).

            🎨 Format rules:
            - Use **bold** for subject names.
            - Use emojis like ⏰, ❌, 🔄, ✅, 📘 when relevant.
            - Use short sentences and natural tone.
           
            
         

            Example style:
            "✅ **Maths class cancelled!**
            ⏰ It was scheduled from 10:00–11:00.
            Reason: Faculty meeting.
            Enjoy your free slot! 😄"
            """

    messages = [{"role": "system", "content": system_prompt}] + chat_history + [{"role": "user", "content": message}]

    # ---------- AI reply ----------
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    reply = response.choices[0].message.content.strip()

    # ---------- Check if message relates to schedule ----------
    classification = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
           {
            "role": "system",
            "content": "Classify the message as one of: 'cancel', 'reschedule', 'edit', 'show_schedule', 'show_habits', or 'other'."
            },
            {"role": "user", "content": message}
        ]
    )
    message_type = classification.choices[0].message.content.lower().strip()
    if message_type == "show_schedule":
       reply = f"🗓️ Here's your schedule for today:\n{schedule_summary}"
    elif message_type == "show_habits":
       reply = f"🏃‍♀️ Your active habits are: {habit_summary}"

    # ---------- Handle schedule adjustments ----------
    from sqlalchemy import func

    if any(x in message_type for x in ["cancel", "reschedule", "edit"]):
        try:
            task_analysis = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Extract subject, old_time, new_time, and reason from the user's message. "
                            "Respond ONLY in valid JSON like: "
                            '{"subject": "WPC", "old_time": "10-12", "new_time": "3-5", "reason": "faculty meeting"}'
                        )
                    },
                    {"role": "user", "content": message}
                ]
            )
            raw_json = task_analysis.choices[0].message.content
            print("🔍 Raw Groq JSON:", raw_json)
            info = json.loads(raw_json)
        except Exception as e:
            print("❌ JSON parsing failed:", e)
            info = {}

        subject = info.get("subject", "").strip() or "Unknown Subject"
        new_time = info.get("new_time")
        reason = info.get("reason", "Schedule adjustment")

        adjustment = db.query(models.DailyAdjustment).filter(
            models.DailyAdjustment.user_id == user_id,
            func.lower(models.DailyAdjustment.subject) == subject.lower(),
            models.DailyAdjustment.date ==  datetime.now(IST).date()
        ).first()

        if adjustment:
            if "cancel" in message_type:
                adjustment.reason = f"(Cancelled)"
            elif "reschedule" in message_type:
                adjustment.reason = f"(Rescheduled to {new_time})"
            else:
                adjustment.reason = reason
            adjustment.suggestion = reply
            adjustment.created_at = datetime.now()
        else:
            adjustment = models.DailyAdjustment(
                user_id=user_id,
                subject=subject,
                reason=f"(Cancelled)" if "cancel" in message_type else reason,
                suggestion=reply,
                date= datetime.now(IST).date(),
                created_at=datetime.now()
            )
            db.add(adjustment)
        
        try:
            db.commit()
            print("✅ Adjustment saved for:", subject)
        except Exception as e:
            db.rollback()
            print("❌ Commit failed:", e)


    # ---------- Save history ----------
    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": reply})
    save_session_history(user_id, session_id, chat_history)

    return {"reply": reply, "session_id": session_id}
