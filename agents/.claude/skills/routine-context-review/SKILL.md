---
name: routine-context-review
description: Revisão semanal do contexto: consolida logs, poda o bloco AUTO do CLAUDE.md e revisa o guia de comandos. Use apenas quando chamada por uma rotina.
---
Siga também a skill routine-shared.
1. Rode `python .claude/skills/context-sync/scripts/render_state.py`.
2. Use o subagente context-curator com o git log dos últimos 7 dias (não há transcript na nuvem).
3. Rode budget.py; se necessário, condense o bloco AUTO.
4. Confira docs/guides/comandos-claude-code.txt contra skills/agentes/scripts existentes.
5. Abra PR DRAFT "context: revisão semanal" com as mudanças (CLAUDE.md, .claude/context/, docs/guides/).
