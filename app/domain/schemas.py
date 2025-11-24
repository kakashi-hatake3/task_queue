from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from app.domain.models import TaskStatus

class TaskCreateResponse(BaseModel):
    task_id: int

class TaskStatusResponse(BaseModel):
    status: str
    create_time: datetime
    start_time: Optional[datetime] = None
    time_to_execute: Optional[float] = None 

    class Config:
        from_attributes = True
