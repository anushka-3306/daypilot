from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import chatbot  # the file you just wrote
from .. import schemas
from ..models import User
from .users import get_current_user

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

@router.post("/")
def chat_with_bot(request: schemas.ChatRequest, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    """
    Main endpoint to handle chatbot queries.
    """
    response = chatbot.process_chat_message(db, user_id=current_user.id, message=request.message)
    return {"reply": response}
