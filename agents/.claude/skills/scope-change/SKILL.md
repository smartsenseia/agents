---
name: scope-change
description: Processo formal para mudar escopo, requisitos ou metas do projeto. Use quando algo novo não mapeia para um IN-xx ou quando uma meta precisa mudar.
disable-model-invocation: true
---
1. Descreva a mudança proposta e o motivo; peça confirmação explícita do usuário.
2. Crie um ADR em project/decisions/ (template em .specify/templates/adr-template.md).
3. Registre em project/change-log.md (data, mudança, motivo, "aprovado por: usuário", ADR).
4. Somente então edite project/01-scope.md e/ou 02-requirements.md.
5. project/08-goals.yaml está protegido por deny: mostre o diff proposto e peça ao USUÁRIO
   que aplique a edição manualmente.
6. Rode /traceability e informe quais specs são afetadas.
