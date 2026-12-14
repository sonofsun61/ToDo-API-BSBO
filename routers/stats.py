from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_async_session
from models import Task
from schemas import TaskDeadline

router = APIRouter(prefix="/stats", tags=["statistics"])


@router.get("/")
async def get_tasks_stats(db: AsyncSession = Depends(get_async_session)) -> dict:
    tasks = (await db.scalars(select(Task))).all()
    by_quadrant = {"Q1": 0, "Q2": 0, "Q3": 0, "Q4": 0}
    by_status = {"completed": 0, "pending": 0}

    for task in tasks:
        by_quadrant[task.quadrant] += 1
        status = "completed" if task.completed else "pending"
        by_status[status] += 1

    return {
        "total_tasks": len(tasks),
        "by_quadrant": by_quadrant,
        "by_status": by_status
    }


@router.get("/deadlines", response_model=list[TaskDeadline])
async def get_deadlines(db: AsyncSession = Depends(get_async_session)):
    query = select(Task).where(Task.completed.is_(False)).order_by(Task.deadline_at, Task.id)
    return (await db.scalars(query)).all()
