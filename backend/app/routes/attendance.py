from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException
from app.routes.auth import get_current_user
from app.database import get_db_connection

router = APIRouter()

@router.post("/checkin")
async def check_in(attendance_data: dict, current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    
    # Check if already checked in today
    today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    existing_checkin = conn.execute(
        'SELECT id FROM attendance WHERE user_id = ? AND check_in >= ? AND check_out IS NULL',
        (current_user["id"], today_start)
    ).fetchone()
    
    if existing_checkin:
        conn.close()
        raise HTTPException(status_code=400, detail="Already checked in today")
    
    # Insert check-in record
    cursor = conn.execute('''
        INSERT INTO attendance (user_id, check_in, latitude, longitude, status)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        current_user["id"],
        datetime.now(),
        attendance_data.get("latitude", 12.9716),  # Default to Bangalore
        attendance_data.get("longitude", 77.5946),
        "present"
    ))
    
    attendance_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return {"message": "Checked in successfully", "attendance_id": attendance_id}

@router.post("/checkout")
async def check_out(current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    
    # Find today's check-in
    today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    attendance_record = conn.execute(
        'SELECT * FROM attendance WHERE user_id = ? AND check_in >= ? AND check_out IS NULL',
        (current_user["id"], today_start)
    ).fetchone()
    
    if not attendance_record:
        conn.close()
        raise HTTPException(status_code=400, detail="No active check-in found")
    
    # Calculate hours worked
    check_out_time = datetime.now()
    check_in_time = datetime.fromisoformat(attendance_record["check_in"].replace('Z', '+00:00'))
    hours_worked = round((check_out_time - check_in_time).total_seconds() / 3600, 2)
    
    # Update check-out
    conn.execute('''
        UPDATE attendance 
        SET check_out = ?, hours_worked = ?
        WHERE id = ?
    ''', (check_out_time, hours_worked, attendance_record["id"]))
    conn.commit()
    conn.close()
    
    return {"message": "Checked out successfully", "hours_worked": hours_worked}

@router.get("/me")
async def get_my_attendance(current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    attendance_records = conn.execute(
        'SELECT * FROM attendance WHERE user_id = ? ORDER BY check_in DESC LIMIT 30',
        (current_user["id"],)
    ).fetchall()
    conn.close()
    
    return [dict(record) for record in attendance_records]