---
name: traceability
description: Gera e verifica a matriz de rastreabilidade REQ → spec → tarefa → teste. Use ao fechar features, em revisões e quando perguntarem se tudo está coberto.
---
Rode `python .claude/skills/traceability/scripts/trace.py` (gera project/07-traceability.md).
Com `--fail-on-gap`, sai com código 1 se algum REQ não tiver spec ou teste.
Convenção: testes citam o requisito no docstring (ex.: "REQ-001").
