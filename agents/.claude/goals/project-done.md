O subagente goal-auditor, executado depois da ÚLTIMA alteração de código desta sessão,
reporta "GOAL_STATUS: ACHIEVED" com 7/7 metas de project/08-goals.yaml.
A cada turno: feche a lacuna de maior prioridade apontada pelo auditor e depois rode o
goal-auditor de novo, em primeiro plano. Restrições: não editar project/, constitution.md,
specs com status approved, tests/validation nem data/raw; nada fora de project/01-scope.md.
Se o auditor reportar BLOCKED por falta de GPU ou de dados, considere a meta impossível
nesta sessão. Ou pare após 30 turnos.
