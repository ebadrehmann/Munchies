from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, SessionLocal, engine
from models import DashboardMessage


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        message = db.scalar(select(DashboardMessage).limit(1))
        if message is None:
            db.add(DashboardMessage(message="Hello from SQLite"))
            db.commit()

    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    with SessionLocal() as db:
        yield db


@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    message = db.scalar(select(DashboardMessage).limit(1))
    if message is None:
        raise HTTPException(status_code=404, detail="Dashboard message not found")
    return {"message": message.message}