---
name: routine-nightly-ralph
description: Uma iteração do método Ralph em execução não assistida na nuvem. Use apenas quando chamada por uma rotina.
---
Siga também a skill routine-shared.
1. Encontre a spec com `status: approved` mais antiga que tenha tarefas [ ] em specs/*/tasks.md.
   Se não houver: registre "nada a fazer (data)" em .claude/ralph/PROGRESS.md e encerre.
2. Faça checkout de `claude/ralph-<NNN>` se existir no remoto; senão crie a partir de main.
3. Leia PROGRESS.md. Implemente no máximo 3 tarefas não bloqueadas, test-first.
4. Rode ruff + pytest. Tarefa só vira [X] com testes verdes.
5. Pule tarefas [GPU] e registre isso.
6. Rode o subagente goal-auditor e anexe o placar ao corpo do PR.
7. Atualize PROGRESS.md, faça push e abra/atualize um PR DRAFT com label ralph.
