
# Airline Ticket WhatsApp Automation SaaS

Production‑ready starter project for automatically detecting airline ticket issuance
and sending WhatsApp notifications.

## Stack
- FastAPI
- PostgreSQL
- APScheduler
- Twilio WhatsApp

## Quick Start

1. Install Python 3.11+
2. pip install -r requirements.txt
3. Copy .env.example → .env and fill credentials
4. python run.py

Visit: http://127.0.0.1:8000

## Flow
Airline Report → Parser → Database → WhatsApp Alert

## Deploy
Works on:
- Render
- Railway
- DigitalOcean
- AWS

Ready for SaaS multi‑tenant extension.
