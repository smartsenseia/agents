#!/usr/bin/env bash
# PreToolUse (Bash): bloqueia comandos destrutivos. Saída 2 = bloqueia e explica ao Claude.
INPUT=$(cat)
CMD=$(jq -r '.tool_input.command // empty' <<<"$INPUT")
[ -z "$CMD" ] && exit 0
block() { echo "Bloqueado por guard-bash: $1. Comando: $CMD" >&2; exit 2; }

grep -Eq 'rm[[:space:]]+-[a-zA-Z]*[rR][a-zA-Z]*[[:space:]]+(/|~|\$HOME|\.|\*)([[:space:]]|/?$)' <<<"$CMD" && block "rm recursivo em diretório amplo"
grep -Eq '(^|[;&|[:space:]])(sudo|mkfs[.a-z0-9]*|shutdown|reboot)([[:space:]]|$)' <<<"$CMD" && block "comando de sistema"
grep -Eq 'dd[[:space:]]+if=' <<<"$CMD" && block "dd"
grep -Eq '(>|tee|mv|cp|rm|sed -i|truncate).*data/raw' <<<"$CMD" && block "data/raw é somente leitura"
grep -Eq 'git[[:space:]]+push[[:space:]].*(-f([[:space:]]|$)|--force)' <<<"$CMD" && block "push forçado"
grep -Eq '(curl|wget)[^|]*\|[[:space:]]*(ba|z)?sh' <<<"$CMD" && block "download direto para o shell"
exit 0
