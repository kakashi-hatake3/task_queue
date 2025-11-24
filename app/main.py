import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.infra.database import engine, Base
from app.api.endpoints import router
from app.services.worker import worker_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    workers = [asyncio.create_task(worker_service.run_worker()) for _ in range(2)]
    
    yield
    
    for w in workers:
        w.cancel()

app = FastAPI(lifespan=lifespan)

app.include_router(router)
