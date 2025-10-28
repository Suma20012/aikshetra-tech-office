from fastapi import APIRouter, Depends
from app.routes.auth import get_current_user
from app.database import get_db_connection

router = APIRouter()

@router.get("/me")
async def get_my_salary(current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    salary_records = conn.execute(
        'SELECT * FROM salary WHERE user_id = ? ORDER BY year DESC, month DESC',
        (current_user["id"],)
    ).fetchall()
    conn.close()
    
    return [dict(record) for record in salary_records]