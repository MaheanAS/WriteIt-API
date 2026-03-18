from fastapi import APIRouter, Depends, HTTPException
from app.database import supabase
from app.auth import get_current_user
from app.schemas.user import UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: dict = Depends(get_current_user)):
    return current_user

@router.delete("/me")
def delete_current_user(current_user: dict = Depends(get_current_user)):
    supabase.table("users").delete().eq("user_id", current_user["user_id"]).execute()
    return {"message": "User deleted successfully"}