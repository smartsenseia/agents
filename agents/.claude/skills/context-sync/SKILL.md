---
name: context-sync
description: Sincroniza o contexto do projeto no CLAUDE.md (estado + decisões + lições) imediatamente. Use quando o usuário pedir ou após mudanças importantes sem commit.
---
1. Rode `python .claude/skills/context-sync/scripts/render_state.py` (estado determinístico).
2. Chame o subagente context-curator com o resumo do que mudou nesta sessão (decisões e armadilhas
   confirmadas pelo usuário) e o caminho do transcript, se disponível.
3. Rode `python .claude/skills/context-sync/scripts/budget.py` e reporte o resultado em 1 linha.
