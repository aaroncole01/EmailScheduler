import argparse
from pathlib import Path
from .storage import QueueStorage
from .models import ScheduledEmail
from .runner import run_due

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="emailscheduler", description="Draft and schedule emails")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Add a scheduled email")
    p_add.add_argument("--to", required=True)
    p_add.add_argument("--subject", required=True)
    p_add.add_argument("--body", required=True)
    p_add.add_argument("--at", required=True, help="When to send (YYYY-MM-DD HH:MM)")
    p_add.add_argument("--from_", default=None, dest="from_", help="Override From address")

    p_list = sub.add_parser("list", help="List queued emails")

    p_run = sub.add_parser("run", help="Dispatch due emails")
    p_run.add_argument("--now", action="store_true", help="Use current time (placeholder)")

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    storage = QueueStorage(Path("data/queue.json"))

    if args.cmd == "add":
        item = ScheduledEmail.create(
            to=args.to,
            subject=args.subject,
            body=args.body,
            at_str=args.at,
            from_=args.from_,
        )
        storage.append(item)
        print(f"Queued: {item.id} -> {item.to} at {item.send_at_iso}")
        return 0

    if args.cmd == "list":
        for item in storage.load_all():
            print(f"{item.id}\t{item.send_at_iso}\t{item.to}\t{item.subject}")
        return 0

    if args.cmd == "run":
        run_due(storage)
        return 0

    return 1

if __name__ == "__main__":
    raise SystemExit(main())
