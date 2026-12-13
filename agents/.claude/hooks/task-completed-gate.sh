#!/usr/bin/env bash
# TaskCompleted: só conclui com lint e testes verdes; depois marca [X] no tasks.md.
INPUT=$(cat)
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
grep -qi '\[coord\]' <<<"$INPUT" && exit 0
if ! OUT=$( (ruff check src tests && pytest -q -x) 2>&1 ); then
  echo "Tarefa não pode ser concluída: lint/testes falhando:" >&2
  echo "$OUT" | tail -20 >&2
  exit 2
fi
ID=$(grep -Eo 'T[0-9]{3}' <<<"$INPUT" | head -1)
if [ -n "$ID" ]; then
  for f in specs/*/tasks.md; do
    sed -i -E "s/^- \[ \] ($ID)\b/- [X] \1/" "$f"
  done
fi
exit 0
