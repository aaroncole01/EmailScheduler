#!/usr/bin/env bash
set -euo pipefail
python -m emailscheduler.cli add \
  --to "alice@example.com" \
  --subject "hello" \
  --body "hi" \
  --at "2025-03-04 21:37"
