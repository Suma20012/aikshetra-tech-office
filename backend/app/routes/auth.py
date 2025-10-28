from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from passlib.context import CryptContext
import os
import json

from app.database import get_db_connection

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    conn = get_db_connection()
    user_data = conn.execute(
        'SELECT * FROM users WHERE email = ?', (email,)
    ).fetchone()
    conn.close()
    
    if user_data is None:
        raise credentials_exception
    
    return dict(user_data)

@router.post("/register")
async def register(user_data: dict, request: Request):
    conn = get_db_connection()
    
    # Check if user already exists
    existing_user = conn.execute(
        'SELECT id FROM users WHERE email = ?', (user_data.get("email"),)
    ).fetchone()
    
    if existing_user:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Hash password
    hashed_password = get_password_hash(user_data.get("password"))
    
    # Get client IP for device fingerprint
    client_ip = request.client.host if request.client else "unknown"
    
    # Insert new user
    cursor = conn.execute('''
        INSERT INTO users (email, full_name, role, phone, password, is_approved, device_fingerprint)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        user_data.get("email"),
        user_data.get("full_name"),
        user_data.get("role", "employee"),
        user_data.get("phone"),
        hashed_password,
        1 if user_data.get("role") == "admin" else 0,
        f"{client_ip}-{datetime.utcnow().timestamp()}"
    ))
    
    user_id = cursor.lastrowid
    conn.commit()
    
    # Get the created user
    new_user = conn.execute(
        'SELECT id, email, full_name, role, phone, is_active, is_approved, created_at FROM users WHERE id = ?', (user_id,)
    ).fetchone()
    conn.close()
    
    return dict(new_user)

@router.post("/login")
async def login(login_data: dict, request: Request):
    conn = get_db_connection()
    user_data = conn.execute(
        'SELECT * FROM users WHERE email = ?', (login_data.get("email"),)
    ).fetchone()
    
    if not user_data or not verify_password(login_data.get("password"), user_data["password"]):
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    if not user_data["is_approved"]:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Account pending admin approval"
        )
    
    # Update last login
    client_ip = request.client.host if request.client else "unknown"
    conn.execute('''
        UPDATE users 
        SET last_login = ?, device_fingerprint = ?, updated_at = ?
        WHERE id = ?
    ''', (datetime.utcnow(), f"{client_ip}-{datetime.utcnow().timestamp()}", datetime.utcnow(), user_data["id"]))
    conn.commit()
    conn.close()
    
    user_dict = dict(user_data)
    del user_dict["password"]
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user_data["email"], "role": user_data["role"]},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user_dict
    }