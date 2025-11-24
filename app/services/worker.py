import asyncio
import random
import time
from datetime import datetime
from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession
from app.infra.database import AsyncSessionLocal
from app.domain.models import Task, TaskStatus

class TaskWorker:
    def __init__(self):
        self.queue = asyncio.Queue()

    async def add_task(self, task_id: int):
        await self.queue.put(task_id)

    async def _process_task(self, task_id: int):
        async with AsyncSessionLocal() as session:
            await self._update_status(session, task_id, TaskStatus.RUN, start_time=datetime.utcnow())
            
            exec_duration = random.randint(0, 10)
            await asyncio.sleep(exec_duration)
            
            await self._update_status(session, task_id, TaskStatus.COMPLETED, exec_time=float(exec_duration))

    async def _update_status(self, session: AsyncSession, task_id: int, status: str, **kwargs):
        stmt = update(Task).where(Task.id == task_id).values(status=status, **kwargs)
        await session.execute(stmt)
        await session.commit()

    async def run_worker(self):
        while True:
            task_id = await self.queue.get()
            try:
                await self._process_task(task_id)
            finally:
                self.queue.task_done()

worker_service = TaskWorker()
