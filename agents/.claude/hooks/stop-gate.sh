#!/usr/bin/env bash
# Stop: NUNCA bloqueia (compatível com /goal e ralph-loop, que também usam o Stop). Só avisa.
cat >/dev/null
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
if command -v ruff >/dev/null && [ -d src ] && ! ruff check -q src tests >/dev/null 2>&1; then
  echo '{"systemMessage": "stop-gate: ruff encontrou problemas em src/ ou tests/."}'
fi
exit 0
