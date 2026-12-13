---
name: team-feature
description: Montar um agent team para implementar as tarefas [P] de uma spec em paralelo, com posse de arquivos. Use em features com várias tarefas independentes.
---
Requer CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 em .claude/settings.json (env). Se estiver 0, avise o usuário e pare. Peça explicitamente um agent team (não subagentes).
1. Leia specs/<spec>/tasks.md e ownership.yaml (nesta pasta).
2. Agrupe as tarefas [P] da fase atual por dono de arquivo; no máximo 4 teammates.
3. Crie um teammate por grupo, usando o tipo de agente indicado em ownership.yaml e passando:
   a spec, as tarefas (IDs T###) e os caminhos que ele pode editar.
4. Tarefas da lista compartilhada DEVEM citar o ID T### (hook task-created-guard);
   tarefas de coordenação começam com "[coord]".
5. Espere todos terminarem; rode `pytest -q` e o subagente code-reviewer antes de encerrar o time.
