# EmailScheduler

EmailScheduler is a simple, solo-friendly tool to draft and schedule emails from the command line. It stores scheduled messages locally (JSON by default) and offers a tiny runner you can hook into cron to dispatch due emails via SMTP.

This project is intentionally minimal: small steps, clear commits, and no runtime guarantees in this repo. It’s designed to mirror how a weekend/evening side project might take shape over time.

## Features (planned/incremental)
- Add a scheduled email to a local queue
- List and inspect queued emails
- Dispatch due emails via a small runner
- Pluggable storage (start with JSON file)
- Basic validation and dry-run

## Quick sketch
```
emailscheduler add \
  --to alice@example.com \
  --subject "Status update" \
  --at "2025-03-04 21:37" \
  --body "..."

emailscheduler run --now
```

## Not in scope (for now)
- Retries/backoff
- HTML templating
- OAuth/modern auth flows
- Concurrency / worker pool

## Dev notes
- Language: Python 3.11+
- No external deps for the first cut (use stdlib `smtplib`, `email`)
- Storage file: `data/queue.json`

## CLI usage (work-in-progress)
- `emailscheduler add --to ... --subject ... --body ... --at "YYYY-MM-DD HH:MM"`
- `emailscheduler list`
- `emailscheduler run`
