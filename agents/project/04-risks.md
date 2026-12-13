# Riscos
| ID | Risco | Prob. | Impacto | Mitigação |
|---|---|---|---|---|
| R-01 | Poucas amostras anotadas | Alta | Alto | Augmentation; validação cruzada por amostra |
| R-02 | Vazamento entre fatias da mesma amostra | Média | Alto | Split por amostra + teste automático (REQ-001) |
| R-03 | Indisponibilidade da GPU | Média | Médio | Fila de treinos; rotinas na nuvem fazem o resto |
