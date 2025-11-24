from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.infra.database import get_db
from app.domain.models import Task
from app.domain.schemas import TaskCreateResponse, TaskStatusResponse
from app.services.worker import worker_service

router = APIRouter()

@router.post("/tasks", response_model=TaskCreateResponse, status_code=status.HTTP_201_CREATED)
async def create_task(db: AsyncSession = Depends(get_db)):
    new_task = Task()
    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)
    
    await worker_service.add_task(new_task.id)
    
    return TaskCreateResponse(task_id=new_task.id)

@router.get("/tasks/{task_id}", response_model=TaskStatusResponse)
async def get_task_status(task_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return TaskStatusResponse(
        status=task.status,
        create_time=task.create_time,
        start_time=task.start_time,
        time_to_execute=task.exec_time
    )
