# Claude Code agents scaffold

A project template for **AI-assisted research software development with Claude Code**. It brings together spec-driven development, specialised subagents, quality hooks and automation in one ready-to-copy structure.

The example domain is **segmentation of coquina carbonate rocks in micro-CT images** (data loader and U-Net training). Replace it with your own project.

> All the content lives in the [`agents/`](agents/) folder. Start with [`agents/README.md`](agents/README.md) (in Portuguese).

## What it includes

- **Spec-Driven Development** with GitHub Spec Kit (`specs/`, `.specify/`): spec, plan, tasks and evaluation protocol for each feature
- **Subagents** for planning, code review, tests, data auditing, training, figures, literature search and more (`.claude/agents/`)
- **Skills**, **hooks** (spec gates, tests, context, YOLO mode with checkpoints) and **rules** loaded by area
- **Long-running work**: `/goal` with an auditor, the Ralph method, `/loop`
- **Cloud routines** integrated with GitHub
- A `CLAUDE.md` that updates itself, and project memory in `.claude/context/`
- Devcontainer, VS Code settings, MCP configuration and git hooks

## Quick start

1. Read `agents/docs/guides/setup-vscode.md` to set up VS Code and the devcontainer
2. Follow `agents/docs/guides/comandos-claude-code.txt` for the commands in order
3. Use `agents/ARVORE.txt` as the map of every file

## Author

Ramon de Paoli Mendes
