from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, chatbot
from ..database import get_db

from ..models import User
from .users import get_current_user

router = APIRouter()

@router.post("/")
def chat_with_bot(
    request: schemas.ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Main endpoint to handle chatbot queries.
    """
    # Optionally get session_id from request if you want multiple sessions
    session_id = getattr(request, "session_id", None)
    
    response = chatbot.process_chat_message(
        db,
        user_id=current_user.id,
        message=request.message,
        session_id=session_id
    )
    return {"reply": response}
