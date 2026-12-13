# Segmentação de coquinas em microCT
Objetivo e escopo: `project/00-charter.md` e `project/01-scope.md` · Metas: `project/08-goals.yaml`

## Comandos
- Testes: `pytest -q` · Validação: `pytest -q -m validation tests/validation`
- Lint/format: `ruff check src tests` · `ruff format src tests`
- Treino (só na workstation com GPU): `python -m src.train --config <arquivo>`
- Metas: `python scripts/goal/check_goals.py --all`

## Convenções (editadas por humano)
- Splits sempre por amostra, nunca por fatia (vazamento).
- `data/raw/` é somente leitura. Derivados vão para `data/processed/`.
- Toda run registra config, seed e commit em `experiments/<run>/`.
- Test-first: o teste existe e falha antes da implementação.
- Nada fora de `project/01-scope.md`; mudanças só via `/scope-change`.
- Código em `src/` só com spec `approved` (o hook spec-gate bloqueia).

## Fluxos (detalhes nas skills)
- SDD: `/sdd-flow` → `/speckit.specify` → `/speckit.clarify` → `/speckit.plan` → `/speckit.tasks` → `/speckit.analyze`
- Implementar: `/speckit.implement`, `.claude/ralph/ralph.sh` ou `/team-feature`
- Objetivo: `/goal-check` (auditoria) · `/goal` com `.claude/goals/project-done.md`
- Monitorar treino: `/loop 10m /check-training` ou `scripts/watchers/on-run-finished.sh`
- YOLO: `/yolo` (checkpoint antes) · desfazer: `/yolo-rollback`
- Times (ligar CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1): `/team-review`, `/team-debug`, `/team-feature`, `/team-paper`
- Contexto: `/context-sync` (normalmente automático via hooks)
- Só o subagente `trainer` usa a GPU. Rotinas na nuvem não têm GPU.

<!-- CONTEXT:AUTO:START (gerado por context-sync e context-curator; não editar à mão) -->
## Estado atual
<!-- STATE:START -->
- (ainda não sincronizado; rode /context-sync)
<!-- STATE:END -->

## Decisões recentes (máx. 8; histórico em `.claude/context/decisions-log.md`)
- (nenhuma ainda)

## Armadilhas aprendidas (máx. 10; completas em `.claude/context/learnings.md`)
- (nenhuma ainda)
<!-- CONTEXT:AUTO:END -->

## Onde aprofundar (ler sob demanda, não importar)
- Arquitetura: `.claude/context/architecture.md`
- Última sessão: `.claude/context/sessions/` (arquivo mais recente)
- Comandos do fluxo de trabalho (para humanos): `docs/guides/comandos-claude-code.txt`
- Setup do VS Code: `docs/guides/setup-vscode.md`
