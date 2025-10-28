from datetime import datetime, date
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, EmailStr, Field
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    EMPLOYEE = "employee"
    TRAINEE = "trainee"

class LeaveStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    APPROVED = "approved"

# User Models
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRole
    phone: str
    is_active: bool = True
    is_approved: bool = False

class UserCreate(UserBase):
    password: str
    device_fingerprint: Optional[str] = None

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    profile_picture: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None
    bank_details: Optional[Dict[str, Any]] = None

class User(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Authentication Models
class Token(BaseModel):
    access_token: str
    token_type: str
    user: User

class TokenData(BaseModel):
    email: Optional[str] = None
    role: Optional[str] = None

# Attendance Models
class AttendanceCheckIn(BaseModel):
    latitude: float
    longitude: float
    device_info: Optional[Dict[str, Any]] = None

class AttendanceRecord(BaseModel):
    user_id: str
    check_in: datetime
    check_out: Optional[datetime] = None
    location: Dict[str, float]
    status: str = "present"

class LeaveRequest(BaseModel):
    start_date: date
    end_date: date
    reason: str
    leave_type: str = "casual"
    supporting_docs: Optional[List[str]] = None

# Task Models
class TaskBase(BaseModel):
    title: str
    description: str
    assigned_to: str
    due_date: datetime
    priority: str = "medium"

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    status: Optional[TaskStatus] = None
    completion_notes: Optional[str] = None
    submitted_files: Optional[List[str]] = None

class Task(TaskBase):
    id: str
    assigned_by: str
    status: TaskStatus
    created_at: datetime
    updated_at: datetime

# Salary Models
class SalaryRecord(BaseModel):
    user_id: str
    month: str
    year: int
    basic_salary: float
    allowances: Dict[str, float] = {}
    deductions: Dict[str, float] = {}
    net_salary: float
    payment_date: Optional[date] = None

# Contact Models
class ContactRequest(BaseModel):
    name: str
    email: EmailStr
    phone: str
    subject: str
    message: str

# Chatbot Models
class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None