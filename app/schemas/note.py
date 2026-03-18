from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from uuid import UUID

class NoteCreate(BaseModel):
    title: str
    content: str
    

class NoteUpdate(BaseModel):
    title: Optional[str]= None
    content: Optional[str]= None
    

class NoteResponse(BaseModel):
    user_id: UUID
    note_id: UUID
    title:str
    content: str
    created_at: datetime
    updated_at: datetime