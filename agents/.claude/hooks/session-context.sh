#!/usr/bin/env bash
# SessionStart: o que é impresso aqui entra no contexto da sessão. Mantenha curto.
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
echo "## Contexto da sessão ($(date '+%Y-%m-%d %H:%M'))"
echo "- Branch: $(git branch --show-current 2>/dev/null) · alterações não commitadas: $(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')"
LAST=$(jq -r '.last_sync_commit // empty' .claude/context/state.json 2>/dev/null)
if [ -n "$LAST" ] && git cat-file -e "$LAST" 2>/dev/null; then
  N=$(git rev-list --count "$LAST"..HEAD 2>/dev/null)
  if [ "${N:-0}" -gt 0 ]; then
    echo "- $N commit(s) desde o último context-sync (podem ser de rotinas na nuvem):"
    git log --oneline "$LAST"..HEAD | head -5 | sed 's/^/    /'
  fi
fi
[ -f .claude/yolo/STATE ] && echo "- YOLO: $(cat .claude/yolo/STATE)"
if [ -f .claude/ralph/PROGRESS.md ]; then
  L=$(grep -Ev '^[[:space:]]*(#|$)' .claude/ralph/PROGRESS.md | tail -n 2)
  [ -n "$L" ] && echo "- Ralph (últimas linhas):" && echo "$L" | sed 's/^/    /'
fi
exit 0
