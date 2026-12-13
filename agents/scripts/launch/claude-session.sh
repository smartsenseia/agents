#!/usr/bin/env bash
# Abre o Claude Code no modo normal. Dentro de container, deixa o bypass (YOLO)
# disponível no Shift+Tab SEM ativá-lo (ative com /yolo, que cria checkpoint antes).
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
if [ -f /.dockerenv ] || [ -n "${REMOTE_CONTAINERS:-}" ] || [ -n "${CODESPACES:-}" ] || [ "${DEVCONTAINER:-}" = "true" ]; then
  exec claude --allow-dangerously-skip-permissions "$@"
else
  echo "Fora de container: YOLO indisponível nesta sessão."
  exec claude "$@"
fi
