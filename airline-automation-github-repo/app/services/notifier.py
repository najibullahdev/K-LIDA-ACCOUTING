
from twilio.rest import Client
from ..config import *

client = Client(TWILIO_SID, TWILIO_TOKEN)

def send_whatsapp(ticket):
    body = f"""
🎫 New Ticket Issued

Airline: {ticket['airline']}
Agent: {ticket['username']}
PNR: {ticket['pnr']}
Cost: ₦{ticket['cost']}
Time: {ticket['issued_at']}
"""

    client.messages.create(
        from_=TWILIO_WHATSAPP,
        to=ALERT_NUMBER,
        body=body
    )
