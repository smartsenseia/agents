Leia .claude/ralph/PROGRESS.md e encontre a spec ativa: a branch atual (NNN-nome) ou,
se não houver, a spec com `status: approved` mais antiga que tenha tarefas [ ] em specs/*/tasks.md.

Escolha UMA tarefa não bloqueada (a primeira [ ] cujas dependências estão [X]; pule [GPU] se não houver GPU).
Implemente test-first. Use subagentes para buscas e leitura de logs; mantenha seu contexto limpo.
Rode `ruff check src tests` e `pytest -q`. Se passar: marque [X] no tasks.md, faça commit com a
mensagem "T###: <resumo>" e registre aprendizados em PROGRESS.md.

Se todas as tarefas da spec estiverem [X] (ou só restarem [GPU]) e os testes passarem, rode o
subagente goal-auditor e, se ele não apontar lacunas desta spec, escreva RALPH_DONE em PROGRESS.md.
