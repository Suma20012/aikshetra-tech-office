import sqlite3
import json
from datetime import datetime
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def init_database():
    conn = sqlite3.connect('aikshetra_office.db')
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL,
            phone TEXT NOT NULL,
            password TEXT NOT NULL,
            is_active BOOLEAN DEFAULT 1,
            is_approved BOOLEAN DEFAULT 0,
            device_fingerprint TEXT,
            department TEXT,
            position TEXT,
            profile_picture TEXT,
            address TEXT,
            date_of_birth TEXT,
            emergency_contact TEXT,
            bank_details TEXT,
            education TEXT,
            work_experience TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP
        )
    ''')
    
    # Create attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            check_in TIMESTAMP NOT NULL,
            check_out TIMESTAMP,
            latitude REAL,
            longitude REAL,
            status TEXT DEFAULT 'present',
            hours_worked REAL DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            assigned_to INTEGER NOT NULL,
            assigned_by INTEGER NOT NULL,
            due_date TIMESTAMP,
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'pending',
            progress INTEGER DEFAULT 0,
            completion_notes TEXT,
            submitted_files TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (assigned_to) REFERENCES users (id),
            FOREIGN KEY (assigned_by) REFERENCES users (id)
        )
    ''')
    
    # Create salary table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS salary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            month INTEGER NOT NULL,
            year INTEGER NOT NULL,
            basic_salary REAL NOT NULL,
            allowances TEXT,
            deductions TEXT,
            net_salary REAL NOT NULL,
            payment_date TIMESTAMP,
            status TEXT DEFAULT 'pending',
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create leave_requests table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leave_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            reason TEXT NOT NULL,
            leave_type TEXT DEFAULT 'casual',
            status TEXT DEFAULT 'pending',
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            reviewed_by INTEGER,
            reviewed_at TIMESTAMP,
            comments TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create contact_submissions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contact_submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create default admin user
    hashed_password = pwd_context.hash("admin123")
    
    cursor.execute('''
        INSERT OR IGNORE INTO users 
        (email, full_name, role, phone, password, is_approved)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', ("admin@aikshetra.com", "Admin User", "admin", "1234567890", hashed_password, 1))
    
    # Create sample employee
    hashed_emp_password = pwd_context.hash("employee123")
    cursor.execute('''
        INSERT OR IGNORE INTO users 
        (email, full_name, role, phone, password, is_approved, department, position)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ("employee@aikshetra.com", "John Employee", "employee", "9876543210", hashed_emp_password, 1, "IT", "Software Developer"))
    
    # Create sample tasks
    cursor.execute('''
        INSERT OR IGNORE INTO tasks 
        (title, description, assigned_to, assigned_by, due_date, priority, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ("Website Redesign", "Redesign company website with modern UI", 2, 1, "2024-12-31 18:00:00", "high", "pending"))
    
    cursor.execute('''
        INSERT OR IGNORE INTO tasks 
        (title, description, assigned_to, assigned_by, due_date, priority, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ("API Documentation", "Document all backend APIs", 2, 1, "2024-12-15 18:00:00", "medium", "in_progress"))
    
    conn.commit()
    conn.close()
    print("✅ SQLite database initialized successfully")

def get_db_connection():
    conn = sqlite3.connect('aikshetra_office.db', check_same_thread=False)
    conn.row_factory = sqlite3.Row  # This enables column access by name
    return conn

# Initialize database when module is imported
init_database()