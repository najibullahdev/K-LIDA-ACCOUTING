
from fastapi import FastAPI
from .database import Base, engine
from .services.scheduler import start_scheduler

app = FastAPI(title="Airline Ticket Automation API")

Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def startup():
    start_scheduler()

@app.get("/health")
def health():
    return {"status": "running"}
