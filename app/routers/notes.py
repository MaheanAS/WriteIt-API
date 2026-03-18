from fastapi import APIRouter, Depends, HTTPException

from app.database import supabase
from app.auth import get_current_user
from app.schemas.note import NoteCreate, NoteUpdate, NoteResponse
from typing import List


router = APIRouter(prefix="/notes", tags=["Notes"])



@router.post("/")
def create_note(note: NoteCreate, current_user: dict = Depends(get_current_user)):
    new_note = {
        "user_id": current_user["user_id"],
        "title": note.title,
        "content": note.content
    }
    supabase.table("notes").insert(new_note).execute()
    return {"message": "Note created successfully"}

@router.get("/", response_model=List[NoteResponse])
def get_notes(current_user: dict = Depends(get_current_user)):
    notes = supabase.table("notes").select("*").eq("user_id", current_user["user_id"]).execute()
    return notes.data

@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: str, current_user: dict = Depends(get_current_user)):
    note = supabase.table("notes").select("*").eq("note_id", note_id).eq("user_id", current_user["user_id"]).execute()
    if not note.data:
        raise HTTPException(status_code=404, detail="Note not found")
    return note.data[0]

@router.patch("/{note_id}")
def update_note(note_id: str, note: NoteUpdate, current_user: dict = Depends(get_current_user)):
    existing_note = supabase.table("notes").select("*").eq("note_id", note_id).eq("user_id", current_user["user_id"]).execute()
    if not existing_note.data:
        raise HTTPException(status_code=404, detail="Note not found")
    updated_note = {
        "title": note.title if note.title else existing_note.data[0]["title"],
        "content": note.content if note.content else existing_note.data[0]["content"]
    }
    supabase.table("notes").update(updated_note).eq("note_id", note_id).execute()
    return {"message": "Note updated successfully"}

@router.delete("/{note_id}")
def delete_note(note_id: str, current_user: dict = Depends(get_current_user)):
    existing_note = supabase.table("notes").select("*").eq("note_id", note_id).eq("user_id", current_user["user_id"]).execute()
    if not existing_note.data:
        raise HTTPException(status_code=404, detail="Note not found")
    supabase.table("notes").delete().eq("note_id", note_id).execute()
    return {"message": "Note deleted successfully"}