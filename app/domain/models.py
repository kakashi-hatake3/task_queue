import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, Enum
from app.infra.database import Base

class TaskStatus(str, enum.Enum):
    IN_QUEUE = "In Queue"
    RUN = "Run"
    COMPLETED = "Completed"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    status = Column(String, default=TaskStatus.IN_QUEUE)
    create_time = Column(DateTime, default=datetime.utcnow)
    start_time = Column(DateTime, nullable=True)
    exec_time = Column(Float, nullable=True)
