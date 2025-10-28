from datetime import datetime
from fastapi import APIRouter
from app.database import get_db_connection

router = APIRouter()

@router.post("/")
async def submit_contact(contact_data: dict):
    conn = get_db_connection()
    
    conn.execute('''
        INSERT INTO contact_submissions (name, email, phone, subject, message)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        contact_data.get("name"),
        contact_data.get("email"),
        contact_data.get("phone"),
        contact_data.get("subject"),
        contact_data.get("message")
    ))
    
    conn.commit()
    conn.close()
    
    return {"message": "Contact form submitted successfully"}