"""Métricas padronizadas de segmentação. Arrays inteiros com rótulos de classe."""
from __future__ import annotations

import numpy as np


def _check(pred: np.ndarray, target: np.ndarray) -> None:
    if pred.shape != target.shape:
        raise ValueError(f"shapes diferentes: {pred.shape} vs {target.shape}")


def iou_per_class(pred: np.ndarray, target: np.ndarray, n_classes: int) -> list[float]:
    """IoU por classe. Classe ausente em pred e target retorna nan."""
    _check(pred, target)
    out = []
    for c in range(n_classes):
        p, t = pred == c, target == c
        union = np.logical_or(p, t).sum()
        out.append(float("nan") if union == 0 else float(np.logical_and(p, t).sum() / union))
    return out


def dice_per_class(pred: np.ndarray, target: np.ndarray, n_classes: int) -> list[float]:
    _check(pred, target)
    out = []
    for c in range(n_classes):
        p, t = pred == c, target == c
        denom = p.sum() + t.sum()
        out.append(float("nan") if denom == 0 else float(2 * np.logical_and(p, t).sum() / denom))
    return out


def porosity(mask: np.ndarray, pore_label: int = 0) -> float:
    """Fração de pixels/voxels rotulados como poro."""
    return float((mask == pore_label).mean())


if __name__ == "__main__":
    a = np.array([[0, 1], [2, 2]])
    print(iou_per_class(a, a, 3), dice_per_class(a, a, 3), porosity(a))
