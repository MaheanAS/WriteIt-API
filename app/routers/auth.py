from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.database import supabase
from app.auth import verify_password, get_password_hash, create_access_token
from app.schemas.user import UserRegister, UserResponse

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def register(user: UserRegister):
    existing_user = supabase.table("users").select("*").eq("email", user.email).execute()
    if existing_user.data:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = get_password_hash(user.password)
    new_user = {
        "name": user.name,
        "email": user.email,
        "hashed_password": hashed_password
    }
    supabase.table("users").insert(new_user).execute()
    return {"message": "User registered successfully"}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    existing_user = supabase.table("users").select("*").eq("email", form_data.username).execute()
    if not existing_user.data:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    user_data = existing_user.data[0]
    if not verify_password(form_data.password, user_data["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    access_token = create_access_token(data={"user_id": user_data["user_id"]})
    return {"access_token": access_token, "token_type": "bearer"}