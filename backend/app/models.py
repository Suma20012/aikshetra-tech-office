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
    REVIEW = "under_review"
    APPROVED = "approved"

class AttendanceStatus(str, Enum):
    PRESENT = "present"
    ABSENT = "absent"
    HALF_DAY = "half_day"
    LEAVE = "on_leave"

# User Models
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRole
    phone: str
    department: Optional[str] = None
    position: Optional[str] = None

class UserCreate(UserBase):
    password: str
    device_fingerprint: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str
    device_fingerprint: Optional[str] = None

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    profile_picture: Optional[str] = None
    address: Optional[str] = None
    date_of_birth: Optional[date] = None
    emergency_contact: Optional[str] = None
    bank_details: Optional[Dict[str, Any]] = None
    education: Optional[List[Dict[str, Any]]] = None
    work_experience: Optional[List[Dict[str, Any]]] = None

class User(UserBase):
    id: str
    is_active: bool = True
    is_approved: bool = False
    created_at: datetime
    updated_at: datetime
    last_login: Optional[datetime] = None
    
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
    status: AttendanceStatus = AttendanceStatus.PRESENT
    hours_worked: Optional[float] = 0.0

class LeaveRequest(BaseModel):
    start_date: date
    end_date: date
    reason: str
    leave_type: str = "casual"
    supporting_docs: Optional[List[str]] = None

class LeaveRecord(BaseModel):
    user_id: str
    start_date: date
    end_date: date
    reason: str
    leave_type: str
    status: LeaveStatus = LeaveStatus.PENDING
    applied_at: datetime
    reviewed_by: Optional[str] = None
    reviewed_at: Optional[datetime] = None
    comments: Optional[str] = None

# Task Models
class TaskBase(BaseModel):
    title: str
    description: str
    assigned_to: str
    due_date: datetime
    priority: str = "medium"
    tags: Optional[List[str]] = []

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    status: Optional[TaskStatus] = None
    completion_notes: Optional[str] = None
    submitted_files: Optional[List[str]] = None
    progress: Optional[int] = Field(0, ge=0, le=100)

class Task(TaskBase):
    id: str
    assigned_by: str
    status: TaskStatus
    progress: int = 0
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None

# Salary Models
class SalaryRecord(BaseModel):
    user_id: str
    month: int
    year: int
    basic_salary: float
    allowances: Dict[str, float] = {}
    deductions: Dict[str, float] = {}
    net_salary: float
    payment_date: Optional[date] = None
    status: str = "pending"

class SalarySlip(BaseModel):
    user_id: str
    slip_url: str
    generated_at: datetime
    month: int
    year: int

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

class ChatResponse(BaseModel):
    response: str
    session_id: Optional[str] = None
    suggestions: Optional[List[str]] = None

# Admin Models
class UserApproval(BaseModel):
    user_id: str
    approved: bool
    comments: Optional[str] = None

class DashboardStats(BaseModel):
    total_employees: int
    active_tasks: int
    pending_leaves: int
    today_attendance: int
    recent_activities: List[Dict[str, Any]]