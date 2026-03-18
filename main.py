from app.routers import auth, notes, users
from fastapi import FastAPI

app = FastAPI(title="Personal Note API", description="A simple API for managing personal notes with user authentication", version="1.0.0") 

app.include_router(auth.router)
app.include_router(notes.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Personal Note API!"}