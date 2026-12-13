#!/usr/bin/env bash
# Roda /goal sem supervisão. Uso: run-goal.sh [project-done|feature-done|audit-only]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
NAME="${1:-project-done}"
COND=$(cat ".claude/goals/$NAME.md")
mkdir -p docs/reports/goal
LOG="docs/reports/goal/run-$(date +%F-%H%M).jsonl"
claude -p "/goal $COND" --permission-mode auto --output-format stream-json --verbose | tee "$LOG"
