---
name: team-debug
description: Montar um agent team para investigar queda de métrica (IoU/Dice) com hipóteses concorrentes. Use quando a causa de uma regressão não for óbvia.
---
Requer CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 em .claude/settings.json (env). Se estiver 0, avise o usuário e pare. Peça explicitamente um agent team (não subagentes).
Crie um agent team com 4 teammates do tipo hypothesis-tester, nomeados:
- h-dados: vazamento/mudança nos splits ou máscaras
- h-augment: augmentation ou normalização
- h-otim: LR, scheduler, batch size
- h-codigo: bug introduzido nos commits desde a última run boa (git log/diff)
Cada um escreve só em docs/findings/<nome>.md e debate com os outros por mensagem.
Se um teste exigir GPU, crie tarefa "[coord] treino" para o teammate trainer (único com GPU).
Você (lead) NÃO investiga: espere todos e sintetize o consenso em docs/findings/CONSENSO.md.
