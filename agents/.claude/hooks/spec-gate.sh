#!/usr/bin/env bash
# PreToolUse (Edit|Write) em src/: exige spec approved + tasks.md (Constituição, princípio I).
# Escape consciente: SPEC_GATE_OFF=1 claude ...
[ "${SPEC_GATE_OFF:-0}" = "1" ] && exit 0
INPUT=$(cat)
FILE=$(jq -r '.tool_input.file_path // .tool_input.path // empty' <<<"$INPUT")
[ -z "$FILE" ] && exit 0
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$ROOT" || exit 0
REL="${FILE#"$ROOT"/}"
case "$REL" in src/*) ;; *) exit 0 ;; esac

BRANCH=$(git branch --show-current 2>/dev/null)
SPEC_DIR=""
[ -n "$BRANCH" ] && [ -d "specs/$BRANCH" ] && SPEC_DIR="specs/$BRANCH"
if [ -z "$SPEC_DIR" ]; then
  ID=$(grep -Eo '[0-9]{3}' <<<"$BRANCH" | head -1)
  [ -n "$ID" ] && SPEC_DIR=$(ls -d specs/"$ID"-* 2>/dev/null | head -1)
fi
if [ -z "$SPEC_DIR" ]; then
  echo "spec-gate: a branch '$BRANCH' não corresponde a nenhuma spec em specs/. Crie a branch NNN-nome da spec (ou rode /speckit.specify) antes de editar src/." >&2
  exit 2
fi
if ! grep -Eq '^status:[[:space:]]*(approved|implemented)' "$SPEC_DIR/spec.md" 2>/dev/null; then
  echo "spec-gate: $SPEC_DIR/spec.md não está 'approved'. Só o usuário aprova specs." >&2
  exit 2
fi
if [ ! -f "$SPEC_DIR/tasks.md" ]; then
  echo "spec-gate: falta $SPEC_DIR/tasks.md (rode /speckit.tasks)." >&2
  exit 2
fi
exit 0
