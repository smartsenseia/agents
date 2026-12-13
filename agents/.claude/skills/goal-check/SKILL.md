---
name: goal-check
description: Auditoria pontual do objetivo do projeto, sem loop. Use quando o usuário perguntar 'terminamos?', antes de releases e nos resumos.
---
1. Chame o subagente goal-auditor em PRIMEIRO PLANO (nunca em segundo plano).
2. Mostre o relatório completo dele, terminando na linha GOAL_STATUS.
3. Não corrija nada. Se houver lacunas, sugira o próximo passo (por exemplo,
   `/goal` com .claude/goals/project-done.md).
