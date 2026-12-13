---
name: yolo
description: Perguntar ao usuário se deseja ativar o YOLO mode (bypassPermissions) e, se ele confirmar, criar um checkpoint antes. Só quando o usuário digitar /yolo.
disable-model-invocation: true
---
1. Verifique se está em container: /.dockerenv, REMOTE_CONTAINERS, CODESPACES ou DEVCONTAINER=true.
   Se não estiver: diga que o YOLO está indisponível aqui e PARE.
2. Mostre em 4 linhas o que muda: sem pedidos de permissão; regras deny continuam valendo;
   .git e .claude ficam graváveis; o rollback será pelo checkpoint.
3. Pergunte EXATAMENTE: "Deseja ativar o YOLO mode? Digite sim para confirmar."
   Use a ferramenta de pergunta ao usuário, se houver. Não interprete silêncio, "ok" ou "pode" como sim.
4. Se a resposta for diferente de "sim": registre "<data> | recusado" em .claude/yolo/checkpoints.log e continue no modo atual.
5. Se for "sim": delegue ao subagente checkpoint-keeper a criação do checkpoint com o motivo "pre-YOLO".
   Só prossiga se ele retornar CHECKPOINT_OK com remote=yes. Se remote=no, avise que o checkpoint
   só existe localmente e pergunte se deseja continuar mesmo assim (de novo, exigir "sim").
6. Escreva "on" em .claude/yolo/STATE e diga ao usuário:
   "Checkpoint <tag> criado. Pressione Shift+Tab até aparecer 'bypass permissions'.
    Para desfazer depois: /yolo-rollback <tag>."
   Você NÃO troca o modo de permissão; quem troca é o usuário.
   Se o bypass não aparecer no Shift+Tab, a sessão não foi aberta com
   scripts/launch/claude-session.sh (flag --allow-dangerously-skip-permissions).
