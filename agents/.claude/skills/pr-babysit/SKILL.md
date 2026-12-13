---
name: pr-babysit
description: Acompanhar um PR: CI vermelho, comentários de revisão, conflitos. Use em /loop ou quando pedirem para cuidar de um PR.
---
1. `gh pr view <n> --json statusCheckRollup,reviews,mergeable` (ou MCP github).
2. CI vermelho: leia só o trecho de falha do log, corrija o mínimo, faça commit no branch do PR.
3. Comentários novos: responda/resolva cada um; mudanças grandes viram pergunta ao usuário.
4. Tudo verde e sem pendências: responda em UMA linha.
Nunca faça merge.
