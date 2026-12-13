---
name: routine-issue-to-spec
description: Converte uma issue com label spec:draft em rascunho de spec.md num PR. Use apenas quando chamada por uma rotina.
---
Siga também a skill routine-shared.
1. Leia a issue (problema, resultado esperado, item de escopo, fora do escopo).
2. Se o item de escopo não existir em project/01-scope.md: comente na issue sugerindo /scope-change e pare.
3. Descubra o próximo NNN livre em specs/. Crie a branch claude/spec-NNN-<slug>.
4. Gere specs/NNN-<slug>/spec.md a partir de .specify/templates/spec-template.md, com status: draft,
   e liste em [NEEDS CLARIFICATION] toda dúvida real (não invente respostas).
5. Abra PR DRAFT "spec NNN: <título>", ligado à issue; adicione o label needs-clarification se houver dúvidas.
