---
name: team-paper
description: Montar um agent team para produzir material de artigo: literatura, figuras e texto de métodos. Use ao preparar manuscritos ou relatórios.
---
Requer CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 em .claude/settings.json (env). Se estiver 0, avise o usuário e pare. Peça explicitamente um agent team (não subagentes).
Crie 3 teammates:
- lit (tipo lit-scout): referências para a seção de discussão, em docs/findings/lit-<tema>.md
- fig (tipo figure-maker): figuras a partir de experiments/best
- metodos (tipo general-purpose): rascunho da seção de métodos em docs/findings/metodos.md,
  baseado em specs/*/plan.md, experiments/best/RUN.md e eval-protocol.md
Regra: nenhum resultado em artigo pode citar trabalho ainda não publicado por título ou tema.
Você (lead) consolida o pacote em docs/findings/PAPER-PACK.md.
