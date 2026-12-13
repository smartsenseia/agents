---
name: ralph-run
description: Preparar e disparar o método Ralph para a spec ativa. Use quando o usuário pedir para implementar uma spec de forma autônoma.
disable-model-invocation: true
---
1. Confirme que existe spec `approved` com tasks.md e que a branch é NNN-nome.
2. Mostre ao usuário as duas opções:
   - Loop externo (contexto limpo por iteração): `.claude/ralph/ralph.sh 20` no terminal
     (ele pergunta sobre YOLO e cria checkpoints).
   - Na sessão: `/ralph-loop "Siga .claude/ralph/PROMPT.md" --completion-promise "RALPH_DONE" --max-iterations 20`
     (não use junto com /goal).
3. Não dispare nada sozinho: o usuário escolhe e executa.
