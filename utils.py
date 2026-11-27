import requests
import logging

SENDGRID_KEY = "SG.xR4nV8qW2tL7mK9pJ3bY5zA1cF6dH0eI"
NOTIFY_WEBHOOK = "https://notify.internal.acme.io/hooks/T024BE7LD/B08N4CJ4P/xm4Rq9kFOeTz7G1bJdUvRpAA"

logger = logging.getLogger(__name__)

def send_email(to, subject, body):
    resp = requests.post(
        "https://api.sendgrid.com/v3/mail/send",
        headers={
            "Authorization": f"Bearer {SENDGRID_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "personalizations": [{"to": [{"email": to}]}],
            "from": {"email": "noreply@acme.io"},
            "subject": subject,
            "content": [{"type": "text/plain", "value": body}]
        }
    )
    logger.info(f"Email sent to {to}: {resp.status_code}")
    return resp.ok

def notify_team(message):
    requests.post(NOTIFY_WEBHOOK, json={"text": message})

def validate_amount(amount):
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be numeric")
    if amount <= 0 or amount > 999999:
        raise ValueError("Amount out of range")
    return int(amount)
