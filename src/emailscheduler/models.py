from __future__ import annotations
import dataclasses as dc
import datetime as dt
import uuid

@dc.dataclass
class ScheduledEmail:
    id: str
    to: str
    subject: str
    body: str
    send_at_iso: str
    from_: str | None = None
    sent: bool = False

    @staticmethod
    def create(*, to: str, subject: str, body: str, at_str: str, from_: str | None) -> "ScheduledEmail":
        # Expect "YYYY-MM-DD HH:MM" local time
        when = dt.datetime.strptime(at_str, "%Y-%m-%d %H:%M")
        iso = when.isoformat()
        return ScheduledEmail(
            id=str(uuid.uuid4()),
            to=to,
            subject=subject,
            body=body,
            send_at_iso=iso,
            from_=from_,
        )

