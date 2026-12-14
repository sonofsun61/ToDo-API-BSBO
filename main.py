# Главный файл приложения
from fastapi import FastAPI

from routers import stats, tasks

app = FastAPI(
    title="ToDo лист API",
    description="API для управления задачами с использованием матрицы Эйзенхауэра",
    version="1.0.0",
    contact={"name": "Тарнов Глеб"}
)

app.include_router(stats.router)
app.include_router(tasks.router)


@app.get("/")
async def root() -> dict:
    return {
        "message": "Привет, студент!",
        "api_title": app.title,
        "api_description": app.description,
        "api_version": app.version,
        "api_author": app.contact["name"]
    }


@app.post("/tasks")
async def create_task(task: dict) -> dict:
    return {"message": "Запись успешно создана!", "task": task}
