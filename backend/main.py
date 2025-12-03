import asyncio
from fastapi import FastAPI, HTTPException
from starlette.responses import JSONResponse
import aiosqlite
import httpx

from models import TaskCreate, SubmissionIn
from db import DB_PATH, init_db, seed_db_if_empty

app = FastAPI(title="Primary Task Service")

_locks = {}
_locks_global = asyncio.Lock()
MICROSERVICE_NOTIFY_URL = "http://127.0.0.1:8001/notify"

@app.on_event("startup")
async def startup():
    await init_db()
    await seed_db_if_empty()

async def get_lock(task_id: int):
    async with _locks_global:
        if task_id not in _locks:
            _locks[task_id] = asyncio.Lock()
        return _locks[task_id]

@app.get("/tasks")
async def tasks():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT * FROM tasks")
        rows = await cur.fetchall()
        return [
            {
                "id": r[0],
                "title": r[1],
                "description": r[2],
                "max_submissions": r[3],
                "submissions_count": r[4]
            }
            for r in rows
        ]

@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT * FROM tasks WHERE id=?", (task_id,))
        r = await cur.fetchone()
        if not r:
            raise HTTPException(404)
        return {
            "id": r[0],
            "title": r[1],
            "description": r[2],
            "max_submissions": r[3],
            "submissions_count": r[4]
        }

@app.post("/tasks")
async def create_task(t: TaskCreate):
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "INSERT INTO tasks (title, description, max_submissions) VALUES (?, ?, ?)",
            (t.title, t.description, t.max_submissions)
        )
        await db.commit()
        return {"id": cur.lastrowid, **t.dict(), "submissions_count": 0}

@app.post("/tasks/{task_id}/submit")
async def submit(task_id: int, s: SubmissionIn):
    lock = await get_lock(task_id)
    async with lock:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("BEGIN")
            cur = await db.execute(
                "SELECT submissions_count, max_submissions FROM tasks WHERE id=?", (task_id,)
            )
            row = await cur.fetchone()
            if not row:
                await db.execute("ROLLBACK")
                raise HTTPException(404)

            count, max_s = row
            if count >= max_s:
                await db.execute("ROLLBACK")
                raise HTTPException(400, "Max submissions reached")

            cur2 = await db.execute(
                "INSERT INTO submissions (task_id, name, email, message) VALUES (?, ?, ?, ?)",
                (task_id, s.name, s.email, s.message)
            )
            await db.execute(
                "UPDATE tasks SET submissions_count = submissions_count + 1 WHERE id=?",
                (task_id,)
            )
            await db.commit()
            sub_id = cur2.lastrowid

    # Notify microservice
    try:
        async with httpx.AsyncClient() as client:
            await client.post(MICROSERVICE_NOTIFY_URL, json={
                "submission_id": sub_id,
                "task_id": task_id,
                "name": s.name,
                "email": s.email,
                "message": s.message
            })
    except:
        pass

    return {"status": "success", "submission_id": sub_id}
