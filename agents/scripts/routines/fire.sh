#!/usr/bin/env bash
# Dispara uma rotina na nuvem via API (/fire).
# Uso: fire.sh "<texto>" [nome_da_rotina]   (padrão: training-report)
# Arquivos esperados (fora do git):
#   ~/.config/claude/routine_<nome>.url    → Fire URL copiada do claude.ai
#   ~/.config/claude/routine_<nome>.token  → token (mostrado uma única vez ao gerar)
set -euo pipefail
TEXT="${1:?uso: fire.sh \"<texto>\" [rotina]}"
NAME="${2:-training-report}"
CFG="$HOME/.config/claude"
URL=$(cat "$CFG/routine_${NAME//-/_}.url")
TOKEN=$(cat "$CFG/routine_${NAME//-/_}.token")
curl -sS -X POST "$URL" \
  -H "Authorization: Bearer $TOKEN" \
  -H "anthropic-beta: experimental-cc-routine-2026-04-01" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg t "$TEXT" '{text: $t}')"
echo
