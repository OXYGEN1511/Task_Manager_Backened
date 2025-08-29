# main.py
from fastapi import FastAPI
from app.db import get_db_connection

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/db")
async def read_root():
    conn = await get_db_connection()
    rows = await conn.fetch("SELECT version();")
    await conn.close()
    return {"Postgres Version": rows[0]["version"]}
