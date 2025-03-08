from __future__ import annotations
import json
from pathlib import Path
from typing import Iterable, List
from .models import ScheduledEmail

class QueueStorage:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def load_all(self) -> List[ScheduledEmail]:
        text = self.path.read_text(encoding="utf-8").strip() or "[]"
        try:
            raw = json.loads(text)
        except json.JSONDecodeError:
            # Guard against accidental file corruption; start fresh.
            raw = []
        items = [ScheduledEmail(**obj) for obj in raw]
        return items

    def save_all(self, items: Iterable[ScheduledEmail]) -> None:
        serial = [dc.__dict__ for dc in items]
        self.path.write_text(json.dumps(serial, ensure_ascii=False, indent=2), encoding="utf-8")

    def append(self, item: ScheduledEmail) -> None:
        items = self.load_all()
        items.append(item)
        self.save_all(items)
