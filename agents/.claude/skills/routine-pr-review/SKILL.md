---
name: routine-pr-review
description: Revisão de PR contra a spec, a constituição e o escopo, disparada por evento do GitHub. Use apenas quando chamada por uma rotina.
---
Siga também a skill routine-shared.
1. Identifique a spec pelo nome da branch ou pelo template do PR. Sem spec: comente pedindo o ID e pare.
2. Verifique: tarefas citadas existem e estão [X]; testes citam REQ; nada fora do escopo
   (subagente scope-guardian); constituição respeitada; diff sem mudanças em data/raw ou tests/validation.
3. Rode `ruff check src tests` e `pytest -q`.
4. Deixe comentários inline para problemas concretos e um comentário-resumo com veredito:
   APROVÁVEL | MUDANÇAS NECESSÁRIAS. Nunca aprove formalmente nem faça merge.
