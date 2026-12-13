---
name: check-training
description: Verificar status de um treino em andamento (progresso, loss, uso de GPU, erros). Use em loops de monitoramento.
---
Rode `python .claude/skills/check-training/scripts/status.py <run_dir>`
(sem argumento: usa a run mais recente em experiments/).
Nunca leia o log inteiro; o script já resume. Para investigar, delegue ao subagente run-monitor.
