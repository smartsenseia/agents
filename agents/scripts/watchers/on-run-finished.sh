#!/usr/bin/env bash
# Espera um treino terminar SEM gastar tokens; depois aciona a avaliação.
# Uso: nohup scripts/watchers/on-run-finished.sh experiments/<run_id> &
set -uo pipefail
RUN="${1:?uso: on-run-finished.sh experiments/<run_id>}"
cd "$(git rev-parse --show-toplevel)" || exit 1
until [ -f "$RUN/metrics.json" ]; do sleep 60; done
echo "$(date -Iseconds) metrics.json encontrado em $RUN"

PAYLOAD=$(jq -c --arg run "$(basename "$RUN")" '. + {run_id: $run}' "$RUN/metrics.json")
if [ -f "$HOME/.config/claude/routine_training_report.token" ]; then
  scripts/routines/fire.sh "$PAYLOAD" training-report     # relatório na nuvem (PR + rascunho Gmail)
else
  claude -p "Use o subagente evaluator para analisar $RUN e comparar com o baseline. Escreva o resumo em $RUN/REPORT.md" \
    --permission-mode acceptEdits
fi
