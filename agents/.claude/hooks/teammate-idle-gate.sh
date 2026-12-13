#!/usr/bin/env bash
# TeammateIdle: se o teammate deixou alterações em src/ ou tests/ com testes quebrados, devolve trabalho.
cat >/dev/null
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
CHANGED=$(git status --porcelain -- src tests 2>/dev/null | wc -l | tr -d ' ')
[ "$CHANGED" = "0" ] && exit 0
if ! OUT=$(pytest -q -x 2>&1); then
  echo "Antes de ficar ocioso: há alterações em src/ ou tests/ e os testes estão falhando. Corrija ou reverta:" >&2
  echo "$OUT" | tail -15 >&2
  exit 2
fi
exit 0
