---
name: team-review
description: Montar um agent team para revisão paralela de um PR ou diff (correção, dados, testes). Use antes de merges importantes.
---
Requer CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 em .claude/settings.json (env). Se estiver 0, avise o usuário e pare. Peça explicitamente um agent team (não subagentes).
Crie um agent team com 3 teammates, nomeados:
- rev-correcao (tipo code-reviewer): lógica, bordas, aderência à spec
- rev-dados (tipo data-auditor): vazamento, splits, uso de data/raw
- rev-testes (tipo test-writer, SOMENTE LEITURA nesta tarefa): cobertura dos critérios de aceite
Cada um revisa o mesmo diff com sua lente e reporta achados por severidade.
Você (lead) não revisa: espere todos e consolide um único relatório sem duplicatas.
