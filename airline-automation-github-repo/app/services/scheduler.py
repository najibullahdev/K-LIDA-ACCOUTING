
from apscheduler.schedulers.background import BackgroundScheduler
from .airline_connector import process_airline

scheduler = BackgroundScheduler()

def start_scheduler():
    scheduler.add_job(
        process_airline,
        "interval",
        minutes=3,
        args=["Air Peace", "https://example.com/report.csv"]
    )
    scheduler.start()
