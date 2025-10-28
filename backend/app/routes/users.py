from fastapi import APIRouter, Depends
from app.routes.auth import get_current_user

router = APIRouter()

@router.get("/me")
async def get_current_user_endpoint(current_user: dict = Depends(get_current_user)):
    return current_user