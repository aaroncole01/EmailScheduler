#!/usr/bin/env python3
from pathlib import Path
from src.emailscheduler.storage import QueueStorage
from src.emailscheduler.runner import run_due

if __name__ == "__main__":
    storage = QueueStorage(Path("data/queue.json"))
    run_due(storage)

