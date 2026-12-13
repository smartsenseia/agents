---
name: yolo-rollback
description: Listar checkpoints e restaurar o working tree para um deles, com confirmação. Só quando o usuário digitar /yolo-rollback.
disable-model-invocation: true
---
1. Peça ao subagente checkpoint-keeper a lista dos últimos checkpoints (tag, data, motivo).
2. Se o usuário não indicou a tag, pergunte qual.
3. Mostre `git diff --stat <tag>` (o que vai mudar).
4. Pergunte: "Restaurar o working tree para <tag>? Digite sim." Só com "sim" exatamente:
   rode `scripts/checkpoint/rollback.sh <tag> --yes` (o script cria antes um checkpoint do estado atual).
5. Escreva "off" em .claude/yolo/STATE e lembre o usuário de voltar o modo com Shift+Tab, se ainda estiver em bypass.
