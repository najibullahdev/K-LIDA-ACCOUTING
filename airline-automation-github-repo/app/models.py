
from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from .database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    airline = Column(String)
    username = Column(String)
    pnr = Column(String, unique=True, index=True)
    cost = Column(Float)
    issued_at = Column(DateTime, default=datetime.utcnow)
