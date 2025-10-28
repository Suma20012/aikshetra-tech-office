from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
import os
from dotenv import load_dotenv

load_dotenv()

# Security
security = HTTPBearer()

app = FastAPI(
    title="AIKshetratech Office Management",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Settings
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

@app.get("/")
async def root():
    return {"message": "Welcome to AIKshetratech Office Management System", "status": "running"}

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "database": "sqlite-connected",
        "version": "1.0.0"
    }

# Import routes
from app.routes import auth, users, attendance, tasks, salary, contact, chatbot

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(attendance.router, prefix="/api/attendance", tags=["Attendance"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["Tasks"])
app.include_router(salary.router, prefix="/api/salary", tags=["Salary"])
app.include_router(contact.router, prefix="/api/contact", tags=["Contact"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["Chatbot"])

print("✅ AIKshetratech Backend started successfully!")
print("📚 API Documentation: http://localhost:8000/api/docs")