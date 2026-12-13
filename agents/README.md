# meu-projeto: scaffold Claude Code

Esqueleto de projeto para desenvolvimento assistido pelo Claude Code, com:
Spec-Driven Development (Spec Kit) · subagentes e agent teams · hooks de qualidade ·
skills · MCPs · método Ralph · /loop · /goal com auditor · YOLO mode com checkpoint ·
rotinas na nuvem integradas ao GitHub · CLAUDE.md que se atualiza sozinho.

O exemplo de domínio (segmentação de coquinas em microCT) serve só para ilustrar;
troque pelos dados do seu projeto.

## Comece aqui
1. `docs/guides/setup-vscode.md`: instalar o VS Code, as extensões e o devcontainer
2. `docs/guides/comandos-claude-code.txt`: comandos em ordem de uso
3. `ARVORE.txt`: mapa de todos os arquivos

## Antes do primeiro uso
- Substitua `SEU_USUARIO` em `.github/CODEOWNERS` e `.claude/cloud/routines.yaml`.
- Troque os textos de exemplo em `project/` e `specs/001-*` pelos do seu projeto.
- **Spec Kit:** o `specify init` gera `.specify/` e os comandos `/speckit.*`, e pode
  sobrescrever arquivos. Ordem recomendada: rode `specify init . --ai claude` primeiro e,
  em seguida, copie `.specify/memory/constitution.md` e `.specify/templates/` deste
  scaffold por cima (ou compare e mescle).
- Se as permissões de execução se perderem ao extrair:
  `find . -name "*.sh" -exec chmod +x {} + && chmod +x .claude/hooks/*.py scripts/git-hooks/pre-commit`
- Ative o pre-commit: `git config core.hooksPath scripts/git-hooks`

## Mapa rápido
| Pasta | Papel |
|---|---|
| `project/` | Planejamento macro: escopo dentro/fora, requisitos, riscos, metas (`08-goals.yaml`) |
| `specs/` | Uma pasta por feature (spec, plan, tasks, eval-protocol…) |
| `.specify/` | Constituição e templates do SDD |
| `.claude/agents/` | Papéis (subagentes e teammates) |
| `.claude/skills/` | Playbooks e procedimentos (`/nome`) |
| `.claude/hooks/` | Regras determinísticas (gates de spec, testes, YOLO, contexto) |
| `.claude/rules/` | Contexto por área (carregado só quando relevante) |
| `.claude/context/` | Memória do projeto que cresce (fora do CLAUDE.md) |
| `.claude/goals/` | Condições prontas para o `/goal` |
| `.claude/cloud/` | Configuração documental das rotinas na nuvem |
| `.claude/ralph/` | Método Ralph (prompt, progresso, loop) |
| `scripts/` | Checkpoint, rollback, watchers, /goal headless, disparo de rotinas |

## Avisos
- Agent teams, `/goal`, rotinas e o plugin Ralph são recursos recentes ou experimentais e
  mudam com frequência. Confira a documentação oficial do Claude Code se algo divergir.
- O YOLO mode (`bypassPermissions`) só deve ser usado dentro do devcontainer.
- Agent teams vêm **desligados** (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=0` em
  `.claude/settings.json`); ligue só ao usar os playbooks `/team-*`.
