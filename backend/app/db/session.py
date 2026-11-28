
import asyncpg

from app.core.config import Settings


async def create_pool():
    ssl_mode = (
        "require"
        if Settings.DB_HOST not in ("localhost", "127.0.0.1")
        else None
    )

    pool = await asyncpg.create_pool(
        host=Settings.DB_HOST,
        port=Settings.DB_PORT,
        database=Settings.DB_NAME,
        user=Settings.DB_USER,
        password=Settings.DB_PASSWORD,
        ssl=ssl_mode
    )

    return pool
