"""JWT authentication."""
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from smartcity.config.settings import get_settings
from smartcity.database.connection import get_db
from smartcity.models.user import User

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2 = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def create_access_token(data):
    s = get_settings()
    to_encode = data.copy()
    to_encode["exp"] = datetime.utcnow() + timedelta(minutes=s.access_token_expire_minutes)
    return jwt.encode(to_encode, s.secret_key, algorithm="HS256")

def get_current_user(token: str = Depends(oauth2), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, get_settings().secret_key, algorithms=["HS256"])
        username = payload.get("sub")
        if not username: raise HTTPException(401)
    except JWTError:
        raise HTTPException(401)
    user = db.query(User).filter(User.username == username).first()
    if not user: raise HTTPException(401)
    return user

def require_role(*roles):
    def checker(user = Depends(get_current_user)):
        if user.role not in roles: raise HTTPException(403, "Not authorized")
        return user
    return checker
