from datetime import date, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_async_session
from models import Task
from schemas import TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])
Session = Annotated[AsyncSession, Depends(get_async_session)]


async def find_task(task_id: int, db: AsyncSession) -> Task:
    task = await db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task


async def save_task(task: Task, db: AsyncSession) -> Task:
    task.saved_quadrant = task.quadrant
    await db.commit()
    await db.refresh(task)
    return task


@router.get("", response_model=list[TaskResponse])
async def get_all_tasks(db: Session):
    return (await db.scalars(select(Task).order_by(Task.id))).all()


@router.get("/quadrant/{quadrant}", response_model=list[TaskResponse])
async def get_tasks_by_quadrant(quadrant: str, db: Session):
    if quadrant not in ("Q1", "Q2", "Q3", "Q4"):
        raise HTTPException(400, "Неверный квадрант. Используйте: Q1, Q2, Q3, Q4")

    important = quadrant in ("Q1", "Q2")
    urgent = quadrant in ("Q1", "Q3")
    cutoff = date.today() + timedelta(days=Task.URGENT_DAYS)
    query = select(Task).where(
        Task.is_important == important,
        Task.deadline_at <= cutoff if urgent else Task.deadline_at > cutoff
    ).order_by(Task.id)
    return (await db.scalars(query)).all()


@router.get("/search", response_model=list[TaskResponse])
async def search_tasks(db: Session, q: str = Query(min_length=2)):
    keyword = q.strip()
    if len(keyword) < 2:
        raise HTTPException(422, "Введите минимум 2 символа")
    query = select(Task).where(
        Task.title.icontains(keyword, autoescape=True)
        | Task.description.icontains(keyword, autoescape=True)
    ).order_by(Task.id)
    tasks = (await db.scalars(query)).all()
    if not tasks:
        raise HTTPException(404, "По данному запросу ничего не найдено")
    return tasks


@router.get("/status/{status}", response_model=list[TaskResponse])
async def get_tasks_by_status(status: str, db: Session):
    if status not in ("completed", "pending"):
        raise HTTPException(404, "Недопустимый статус. Используйте: completed или pending")
    query = select(Task).where(Task.completed == (status == "completed")).order_by(Task.id)
    return (await db.scalars(query)).all()


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task_by_id(task_id: int, db: Session):
    return await find_task(task_id, db)


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate, db: Session):
    new_task = Task(**task.model_dump())
    db.add(new_task)
    return await save_task(new_task, db)


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task_update: TaskUpdate, db: Session):
    task = await find_task(task_id, db)
    changes = task_update.model_dump(exclude_unset=True)
    if "completed" in changes and changes["completed"] != task.completed:
        task.completed_at = datetime.now() if changes["completed"] else None
    for field, value in changes.items():
        setattr(task, field, value)
    return await save_task(task, db)


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def complete_task(task_id: int, db: Session):
    task = await find_task(task_id, db)
    task.completed = True
    task.completed_at = datetime.now()
    return await save_task(task, db)


@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
async def delete_task(task_id: int, db: Session) -> dict:
    task = await find_task(task_id, db)
    await db.delete(task)
    await db.commit()
    return {"message": "Задача успешно удалена", "id": task.id, "title": task.title}
