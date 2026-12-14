# ToDo лист API

API для управления задачами по матрице Эйзенхауэра. Задачи хранятся в памяти
и распределены по четырём квадрантам по важности и срочности.
При перезапуске сервера восстанавливаются четыре исходные задачи.

**Технологии** — Python, FastAPI, Pydantic, Uvicorn.

## Запуск

В корневой папке проекта выполните команды в Bash (Linux или WSL).
В Git Bash на Windows для активации используйте `source venv/Scripts/activate`.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

[Открыть API](http://127.0.0.1:8000/) · [Swagger UI](http://127.0.0.1:8000/docs) · [ReDoc](http://127.0.0.1:8000/redoc)

## Маршруты

| Метод | Путь | Результат |
| --- | --- | --- |
| GET | `/` | Сведения об API |
| GET | `/api/v1/tasks` | Все задачи и их количество |
| GET | `/api/v1/tasks/quadrant/{quadrant}` | Задачи квадранта Q1, Q2, Q3 или Q4 |
| GET | `/api/v1/tasks/status/{status}` | Задачи со статусом completed или pending |
| GET | `/api/v1/tasks/search?q=проект` | Поиск в названии и описании, минимум 2 символа |
| GET | `/api/v1/tasks/{task_id}` | Задача по числовому ID |
| POST | `/api/v1/tasks/` | Создание задачи (201) |
| PUT | `/api/v1/tasks/{task_id}` | Обновление переданных полей |
| PATCH | `/api/v1/tasks/{task_id}/complete` | Завершение задачи с отметкой времени |
| DELETE | `/api/v1/tasks/{task_id}` | Удаление задачи (204) |
| GET | `/api/v1/stats/` | Статистика по квадрантам и статусам |

**Автор** — Тарнов Глеб
