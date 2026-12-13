#!/usr/bin/env bash
# PreCompact: sincroniza o contexto ANTES de a conversa ser compactada.
# 1) determinístico e síncrono: estará no CLAUDE.md relido após a compactação
# 2) semântico e assíncrono: o curador extrai decisões/lições do transcript
[ -n "${CONTEXT_SYNC_RUNNING:-}" ] && exit 0
INPUT=$(cat)
TRANSCRIPT=$(jq -r '.transcript_path // empty' <<<"$INPUT")
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

python3 .claude/skills/context-sync/scripts/render_state.py >/dev/null 2>&1

if [ -n "$TRANSCRIPT" ] && command -v claude >/dev/null && command -v flock >/dev/null; then
  (
    flock -n 9 || exit 0
    CONTEXT_SYNC_RUNNING=1 claude -p \
      "Use o subagente context-curator para atualizar o contexto do projeto a partir do transcript $TRANSCRIPT" \
      --permission-mode acceptEdits >> .claude/context/sync.log 2>&1
  ) 9>.claude/context/.lock &
fi
exit 0
