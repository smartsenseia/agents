#!/usr/bin/env bash
# TaskCreated (agent teams): toda tarefa cita um T### existente; coordenação começa com [coord].
INPUT=$(cat)
grep -qi '\[coord\]' <<<"$INPUT" && exit 0
ID=$(grep -Eo 'T[0-9]{3}' <<<"$INPUT" | head -1)
if [ -z "$ID" ]; then
  echo "task-created-guard: toda tarefa do time deve citar um ID T### de specs/*/tasks.md (ou começar com [coord])." >&2
  exit 2
fi
if ! grep -q "$ID" "${CLAUDE_PROJECT_DIR:-.}"/specs/*/tasks.md 2>/dev/null; then
  echo "task-created-guard: $ID não existe em nenhum specs/*/tasks.md." >&2
  exit 2
fi
exit 0
