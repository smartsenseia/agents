#!/usr/bin/env bash
# PreToolUse: segunda camada de proteção (vale em qualquer modo; crucial em YOLO).
# A primeira camada são as regras deny do settings.json, que valem até em bypassPermissions.
INPUT=$(cat)
TOOL=$(jq -r '.tool_name // empty' <<<"$INPUT")
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
block() { echo "Bloqueado por yolo-guard: $1" >&2; exit 2; }

if [ "$TOOL" = "Bash" ]; then
  CMD=$(jq -r '.tool_input.command // empty' <<<"$INPUT")
  grep -Eq 'git[[:space:]]+(tag[[:space:]]+(-d|--delete)|push[[:space:]].*:refs/tags/checkpoint|update-ref[[:space:]]+-d[[:space:]]+refs/tags/checkpoint)' <<<"$CMD" && block "não é permitido apagar checkpoints"
  grep -Eq 'git[[:space:]]+push[[:space:]]+[^ ]+[[:space:]]+(HEAD:)?(main|master)([[:space:]]|$)' <<<"$CMD" && block "push direto na main"
  grep -Eq '(^|[[:space:]])(chmod|chown)[[:space:]].*(\.git|\.claude/hooks|data/raw)' <<<"$CMD" && block "alterar permissões de áreas protegidas"
  grep -Eq '(rm|mv)[[:space:]].*\.claude/(hooks|settings\.json)' <<<"$CMD" && block "remover hooks/configuração"
  exit 0
fi

FILE=$(jq -r '.tool_input.file_path // .tool_input.path // empty' <<<"$INPUT")
[ -z "$FILE" ] && exit 0
case "$FILE" in
  /*) case "$FILE" in "$ROOT"/*|/tmp/*) ;; *) block "escrita fora do projeto: $FILE" ;; esac ;;
esac
case "${FILE#"$ROOT"/}" in
  .claude/hooks/*|.claude/settings.json) block "hooks e settings só podem ser editados por você, fora do YOLO" ;;
  .git/*) block "escrita direta em .git" ;;
esac
exit 0
