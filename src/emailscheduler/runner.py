from __future__ import annotations
import datetime as dt
import smtplib
from email.message import EmailMessage
from .storage import QueueStorage


def _should_send(send_at_iso: str, now: dt.datetime | None = None) -> bool:
    now = now or dt.datetime.now()
    try:
        when = dt.datetime.fromisoformat(send_at_iso)
    except ValueError:
        return False
    return when <= now


def _build_message(item) -> EmailMessage:
    msg = EmailMessage()
    msg["To"] = item.to
    msg["From"] = item.from_ or "noreply@example.com"
    msg["Subject"] = item.subject
    msg.set_content(item.body)
    return msg


def run_due(storage: QueueStorage) -> int:
    items = storage.load_all()
    sent = 0
    for item in items:
        if item.sent:
            continue
        if _should_send(item.send_at_iso):
            # In this repository we don't actually send; prepare message only.
            _ = _build_message(item)
            item.sent = True
            sent += 1
    storage.save_all(items)
    print(f"Dispatched {sent} email(s)")
    return sent
