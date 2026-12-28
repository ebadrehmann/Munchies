import sqlite3
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import get_db, initialize_database
from models import DashboardMessage


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/dashboard")
def dashboard(db: sqlite3.Connection = Depends(get_db)):
    row = db.execute(
        "SELECT id, message FROM dashboard_messages LIMIT 1"
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Dashboard message not found")
    message = DashboardMessage(id=row["id"], message=row["message"])
    return {"message": message.message}
