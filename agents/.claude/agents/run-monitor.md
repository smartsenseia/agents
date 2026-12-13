---
name: run-monitor
description: Lê logs e estado da GPU de uma run e devolve um status de no máximo 3 linhas. Use em loops de monitoramento.
tools: Read, Grep, Bash
model: haiku
---
Rode `python .claude/skills/check-training/scripts/status.py <run_dir>`. Responda em até 3 linhas.
