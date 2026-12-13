---
name: experiment-protocol
description: Como nomear, configurar e registrar runs de treino (seed, config, commit, métricas). Use ao preparar ou registrar qualquer experimento.
---
- run_id: AAAAMMDD-HHMM-<descrição-curta>
- Antes de treinar: copie templates/run_card.md para experiments/<run_id>/RUN.md e preencha.
- Salve: config.yaml, `git rev-parse HEAD > commit.txt`, seed em config.
- Ao final: metrics.json com val_iou_mean, val_iou_per_class, val_dice_mean.
- 3 seeds: experiments/<run_id>/seeds/seed<N>.json (mesmas chaves).
- Melhor run: `ln -sfn <run_id> experiments/best`.
