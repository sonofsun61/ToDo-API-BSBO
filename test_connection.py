import asyncio

from sqlalchemy import text

from database import engine, init_db


async def test_connection():
    print("Проверка подключения к PostgreSQL...")
    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT 1"))
            print("Подключение успешно!")
            print(f"Результат тестового запроса: {result.scalar()}")

        print("Создание таблиц...")
        await init_db()
        print("Все проверки пройдены!")
        print("База данных готова к работе.")
    except Exception as error:
        print(f"Ошибка подключения: {error}")
        print("Проверьте DATABASE_URL в .env и доступность PostgreSQL.")
        raise SystemExit(1) from error
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(test_connection())
