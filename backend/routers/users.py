from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from datetime import timedelta
from ..database import get_db
from ..models import User
from ..schemas import UserCreate, UserOut,UserLogin
from ..auth import hash_password, verify_password,create_access_token,decode_access_token

from datetime import datetime
router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("/register", response_model=UserOut)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = hash_password(user.password)
    new_user = User(email=user.email, password=hashed,full_name=user.full_name,dob=user.dob,role=user.role,created_at=datetime.now())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    logged_user = db.query(User).filter(User.email == user.email).first()

    if not logged_user or not verify_password(user.password, logged_user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    logged_user.last_login=datetime.now()
    db.commit()
    access_token = create_access_token({"sub": user.email})

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "id": logged_user.id,                # ✅ add this
        "full_name": logged_user.full_name,  # already there
        "email": logged_user.email           # optional but nice to include
    }

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = db.query(User).filter(User.email == payload.get("sub")).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user