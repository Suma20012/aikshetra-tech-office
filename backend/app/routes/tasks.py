from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from app.routes.auth import get_current_user
from app.database import get_db_connection

router = APIRouter()

@router.post("/")
async def create_task(task_data: dict, current_user: dict = Depends(get_current_user)):
    if current_user["role"] not in ["admin", "employee"]:
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    
    conn = get_db_connection()
    
    # Insert task
    cursor = conn.execute('''
        INSERT INTO tasks (title, description, assigned_to, assigned_by, due_date, priority, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        task_data.get("title"),
        task_data.get("description"),
        task_data.get("assigned_to"),
        current_user["id"],
        task_data.get("due_date"),
        task_data.get("priority", "medium"),
        "pending"
    ))
    
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return {"message": "Task created successfully", "task_id": task_id}

@router.get("/")
async def get_my_tasks(current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    tasks = conn.execute('''
        SELECT t.*, u1.full_name as assigned_to_name, u2.full_name as assigned_by_name
        FROM tasks t
        LEFT JOIN users u1 ON t.assigned_to = u1.id
        LEFT JOIN users u2 ON t.assigned_by = u2.id
        WHERE t.assigned_to = ? OR t.assigned_by = ?
        ORDER BY t.created_at DESC
    ''', (current_user["id"], current_user["id"])).fetchall()
    conn.close()
    
    return [dict(task) for task in tasks]