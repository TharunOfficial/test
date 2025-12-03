from fastapi import FastAPI
from pydantic import BaseModel
import asyncio

class Notify(BaseModel):
    submission_id: int
    task_id: int
    name: str
    email: str
    message: str | None = None

app = FastAPI(title="Notify Microservice")

@app.post("/notify")
async def notify(n: Notify):
    print(f"[notify] Submission={n.submission_id}, Task={n.task_id}, Name={n.name}")
    await asyncio.sleep(0.1)
    return {"received": True}
