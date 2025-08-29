# db.py
import asyncpg

DATABASE_URL = "postgresql://postgres:eulogik123@localhost:5432/AI_Task_Manages"

async def get_db_connection():
    return await asyncpg.connect(DATABASE_URL)
