from pydantic import BaseModel, Field
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    description: str
    max_submissions: int = Field(5, ge=1)

class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    max_submissions: int
    submissions_count: int

class SubmissionIn(BaseModel):
    name: str
    email: str
    message: Optional[str] = None

class SubmissionOut(BaseModel):
    id: int
    task_id: int
    name: str
    email: str
    message: Optional[str]
    created_at: str
