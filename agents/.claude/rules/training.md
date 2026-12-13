---
paths:
  - "src/train/**"
  - "experiments/**"
---
# Regras de treino
- Só o subagente trainer inicia treinos; um por vez na GPU.
- Toda run: experiments/<run_id>/{config.yaml, seed, commit.txt, train.log, metrics.json}.
- Métricas finais com 3 seeds em experiments/<run>/seeds/seed<N>.json.
- experiments/best aponta para a melhor run (link simbólico).
