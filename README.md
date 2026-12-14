# ToDo лист API

API для просмотра задач по матрице Эйзенхауэра. Задачи хранятся в памяти
и распределены по четырём квадрантам по важности и срочности.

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

## GET-запросы

| Путь | Результат |
| --- | --- |
| `/` | Сведения об API |
| `/tasks` | Все задачи и их количество |
| `/tasks/quadrant/{quadrant}` | Задачи квадранта Q1, Q2, Q3 или Q4 |
| `/tasks/stats` | Статистика по квадрантам и статусам |
| `/tasks/status/{status}` | Выполненные (completed) или невыполненные (pending) |
| `/tasks/search?q=проект` | Поиск в названии и описании, минимум 2 символа |
| `/tasks/{task_id}` | Задача по числовому ID |

## POST /tasks

Учебный маршрут возвращает переданный JSON-объект без проверки его полей.
Список задач при этом не меняется.

**Автор** — Тарнов Глеб
