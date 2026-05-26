"""Auth endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel
from smartcity.database.connection import get_db
from smartcity.models.user import User
from smartcity.auth import create_access_token, get_current_user
from passlib.context import CryptContext

router = APIRouter(prefix="/auth", tags=["auth"])
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserCreate(BaseModel):
    username: str; email: str; password: str; role: str = "viewer"

@router.post("/register", status_code=201)
def register(data: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == data.username).first():
        raise HTTPException(400, "Username taken")
    db.add(User(username=data.username, email=data.email, hashed_password=pwd.hash(data.password), role=data.role))
    db.commit()
    return {"status": "created"}

@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form.username).first()
    if not user or not pwd.verify(form.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials")
    return {"access_token": create_access_token({"sub": user.username, "role": user.role}), "token_type": "bearer"}

@router.get("/me")
def me(user = Depends(get_current_user)):
    return {"username": user.username, "email": user.email, "role": user.role}
