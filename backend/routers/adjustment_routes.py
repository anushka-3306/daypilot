from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import DailyAdjustment
from .users import get_current_user
from ..schemas import AdjustmentOut
from datetime import date
from typing import List

router = APIRouter(prefix="/adjustments", tags=["Adjustments"])

@router.get("/today", response_model=List[AdjustmentOut])
def get_todays_adjustments(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    """
    Fetch all AI daily adjustments for the current user (for today's schedule tab).
    """
    return (
        db.query(DailyAdjustment)
        .filter(
            (DailyAdjustment.user_id == current_user.id)
            & (DailyAdjustment.date == date.today())
        )
        .order_by(DailyAdjustment.created_at.desc())
        .all()
    )
