---
name: routine-weekly-digest
description: Resumo semanal do projeto: PRs, rastreabilidade, placar de metas e desvio de escopo. Use apenas quando chamada por uma rotina.
---
Siga também a skill routine-shared.
1. PRs mesclados e abertos nos últimos 7 dias (GitHub).
2. Rode trace.py e o subagente goal-auditor; capture o placar (ex.: 5/7, faltam G-04, G-07).
3. Verifique desvio de escopo: `python scripts/goal/check_goals.py --scope-drift`.
4. Escreva docs/reports/weekly/<AAAA-WW>.md e abra PR DRAFT.
5. Se o conector Google Drive estiver disponível, crie também um documento com o mesmo conteúdo.
6. Crie um RASCUNHO no Gmail: assunto "Resumo semanal <projeto> <data>", com placar, 3 destaques e 3 riscos.
