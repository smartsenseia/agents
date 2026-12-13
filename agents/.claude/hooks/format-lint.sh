#!/usr/bin/env bash
# PostToolUse (Edit|Write): formata e checa arquivos Python com ruff.
# Saída 2 em PostToolUse devolve o feedback ao Claude (a edição já aconteceu).
INPUT=$(cat)
FILE=$(jq -r '.tool_input.file_path // empty' <<<"$INPUT")
[[ "$FILE" != *.py ]] && exit 0
command -v ruff >/dev/null || exit 0
ruff format -q "$FILE" 2>/dev/null
ruff check -q --fix "$FILE" >/dev/null 2>&1
if ! OUT=$(ruff check "$FILE" 2>&1); then
  echo "ruff ainda aponta problemas em $FILE:" >&2
  echo "$OUT" | head -20 >&2
  exit 2
fi
exit 0
