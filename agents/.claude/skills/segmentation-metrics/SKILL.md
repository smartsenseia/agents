---
name: segmentation-metrics
description: Calcular e reportar métricas de segmentação (IoU, Dice, porosidade) de forma padronizada. Use ao avaliar modelos ou comparar runs.
---
Use sempre `scripts/metrics.py`; nunca reimplemente métricas.
```python
import importlib.util, numpy as np
spec = importlib.util.spec_from_file_location("m", ".claude/skills/segmentation-metrics/scripts/metrics.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.iou_per_class(pred, target, n_classes=3); m.dice_per_class(pred, target, 3); m.porosity(mask, pore_label=0)
```
Reporte média ± desvio por classe e por amostra; métricas finais com 3 seeds.
