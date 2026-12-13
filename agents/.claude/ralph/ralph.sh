#!/usr/bin/env bash
# Ralph externo: uma sessão nova (contexto limpo) por iteração.
# Uso: .claude/ralph/ralph.sh [max_iteracoes]
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
MAX=${1:-20}

in_container() { [ -f /.dockerenv ] || [ -n "${REMOTE_CONTAINERS:-}" ] || [ -n "${CODESPACES:-}" ] || [ "${DEVCONTAINER:-}" = "true" ]; }

read -r -p "Ativar YOLO mode para este Ralph loop? Digite sim para confirmar: " RESP
if [ "$RESP" = "sim" ]; then
  if ! in_container; then
    echo "YOLO recusado: fora de container. Seguindo em modo auto."
    MODE=(--permission-mode auto)
  else
    OUT=$(scripts/checkpoint/checkpoint.sh "pre-ralph YOLO") || { echo "Checkpoint falhou. Abortando."; exit 1; }
    echo "$OUT"
    echo on > .claude/yolo/STATE
    MODE=(--dangerously-skip-permissions)
  fi
else
  MODE=(--permission-mode auto)   # troque para acceptEdits se preferir mais conservador
fi

trap 'echo off > .claude/yolo/STATE' EXIT

for i in $(seq 1 "$MAX"); do
  echo "=== Iteração $i/$MAX (${MODE[*]}) ==="
  NO_PUSH=1 scripts/checkpoint/checkpoint.sh "ralph iter $i" > /dev/null || true
  claude -p "$(cat .claude/ralph/PROMPT.md)" "${MODE[@]}"
  if grep -q "RALPH_DONE" .claude/ralph/PROGRESS.md; then
    echo "RALPH_DONE encontrado. Encerrando."
    break
  fi
done
