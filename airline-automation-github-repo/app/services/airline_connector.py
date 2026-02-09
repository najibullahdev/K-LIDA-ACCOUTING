
import requests
from ..database import SessionLocal
from ..models import Ticket
from .parser import parse_csv
from .notifier import send_whatsapp

def process_airline(name, url):
    file = "report.csv"
    r = requests.get(url)
    open(file, "wb").write(r.content)

    tickets = parse_csv(file)

    db = SessionLocal()

    for t in tickets:
        exists = db.query(Ticket).filter(Ticket.pnr == t["pnr"]).first()
        if not exists:
            db.add(Ticket(airline=name, **t))
            db.commit()
            send_whatsapp({**t, "airline": name})
