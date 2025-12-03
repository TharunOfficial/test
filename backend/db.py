import aiosqlite
from pathlib import Path

DB_PATH = Path(__file__).parent / "data.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            max_submissions INTEGER NOT NULL DEFAULT 5,
            submissions_count INTEGER NOT NULL DEFAULT 0
        )
        """)
        await db.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT,
            created_at TEXT NOT NULL DEFAULT (datetime('now')),
            FOREIGN KEY(task_id) REFERENCES tasks(id)
        )
        """)
        await db.commit()

async def seed_db_if_empty():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT count(*) FROM tasks")
        row = await cur.fetchone()
        count = row[0] if row else 0
        if count == 0:
            sample = [
                ("Task Alpha", "This is the description for Task Alpha.", 3),
                ("Task Beta", "Detailed description for Task Beta.", 2),
                ("Task Gamma", "Long description for Task Gamma.", 5),
            ]
            for title, desc, max_s in sample:
                await db.execute(
                    "INSERT INTO tasks (title, description, max_submissions) VALUES (?, ?, ?)",
                    (title, desc, max_s)
                )
            await db.commit()
