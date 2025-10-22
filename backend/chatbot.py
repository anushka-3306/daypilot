import os
from groq import Groq
from datetime import datetime, date
from . import models
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import json

load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def process_chat_message(db: Session, user_id: int, message: str):
    """
    Smart academic assistant chatbot (Groq version)
    - Responds to general student queries
    - Detects schedule-related issues & stores adjustments
    """

    system_prompt = """
    You are a smart academic assistant named DayPilot.
    You help students with academic and schedule-related issues.
    If a user talks about a cancelled lecture, feeling unwell, or wanting to reorganize their day,
    suggest a productive or relaxing activity that fits.
    Keep your response short and natural.
    """

    # ✅ Step 1: Generate main chatbot reply
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # ✅ Updated model (replaces 11b-text-preview)
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message}
        ]
    )
    reply = response.choices[0].message.content.strip()

    # ✅ Step 2: Check if message implies a schedule adjustment
    classification = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # ✅ lightweight classifier model
        messages=[
            {"role": "system", "content": "Does this message indicate a schedule adjustment like a class being cancelled, rescheduled, or a health issue? Answer only 'yes' or 'no'."},
            {"role": "user", "content": message}
        ]
    )
    is_adjustment = classification.choices[0].message.content.lower().strip() == "yes"

    # ✅ Step 3: Extract details and store adjustment
    if is_adjustment:
        task_analysis = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "From this message, extract what part of the day or subject needs schedule adjustment. Reply in JSON: {\"day\": \"today/tomorrow/etc\", \"time\": \"e.g. 1-2 PM\", \"reason\": \"short phrase\"}"},
                {"role": "user", "content": message}
            ]
        )

        try:
            info = json.loads(task_analysis.choices[0].message.content)
            reason = info.get("reason", "Schedule adjustment")
        except Exception:
            reason = "Schedule adjustment"

        adjustment = models.DailyAdjustment(
            user_id=user_id,
            reason=reason,
            suggestion=reply,
            date=date.today(),
            created_at=datetime.now()
        )
        db.add(adjustment)
        db.commit()

    return reply
