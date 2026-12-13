---
name: sdd-flow
description: Orquestra o planejamento do projeto e o fluxo Spec-Driven Development com seus gates. Use no início do projeto ou ao iniciar uma nova feature.
---
## Nível projeto (uma vez; revise a cada marco)
1. Conduza o usuário por project/00-charter.md → 01-scope.md (DENTRO/FORA explícitos) →
   02-requirements.md → 03-success-criteria.md → 04-risks.md → 05-roadmap.md → 08-goals.yaml.
   Pergunte; não invente fatos do domínio. Cada meta em 08-goals.yaml precisa de um `check` executável.
2. Peça ao usuário que revise e aprove o escopo.

## Nível feature
| Fase | Comando | Gate |
|---|---|---|
| Especificar | /speckit.specify | sem detalhes de implementação |
| Esclarecer | /speckit.clarify | zero [NEEDS CLARIFICATION] |
| Checklist | /speckit.checklist | todos os itens ok |
| Aprovação | **usuário** muda status para approved | só o usuário |
| Planejar | /speckit.plan (+ subagente planner, scope-guardian) | Constitution Check ok |
| Tarefas | /speckit.tasks | toda tarefa com T### e [US#] |
| Analisar | /speckit.analyze | sem inconsistência crítica |
| Implementar | /speckit.implement, ralph.sh ou /team-feature | hooks + eval-protocol |
| Rastrear | /traceability | todo REQ com teste |

Branch git = nome da pasta da spec (NNN-nome); o hook spec-gate depende disso.
