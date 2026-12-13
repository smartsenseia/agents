Para a spec em specs/<NNN-nome>/ (substitua): todas as tarefas de tasks.md estão marcadas [X]
(exceto as marcadas [GPU], que podem ficar pendentes), `ruff check src tests` e `pytest -q` passam,
e o subagente goal-auditor confirma os critérios do eval-protocol.md da spec, executado depois da
última alteração de código. Não editar a spec, project/ nem tests/validation. Ou pare após 20 turnos.
