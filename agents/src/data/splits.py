"""Split de amostras em treino/validação/teste, sempre por amostra (ADR-0002, REQ-001)."""
from __future__ import annotations

import random

SPLITS = ("train", "val", "test")


def split_by_sample(samples: list[str], ratios: tuple[float, float, float] = (0.7, 0.15, 0.15),
                    seed: int = 0) -> dict[str, list[str]]:
    """Divide amostras únicas em train/val/test de forma determinística.

    Fatias da mesma amostra herdam o split da amostra (ver assign_slices).
    """
    if abs(sum(ratios) - 1.0) > 1e-6:
        raise ValueError(f"proporções devem somar 1, receberam {ratios}")
    uniq = sorted(set(samples))
    if len(uniq) < 3:
        raise ValueError("são necessárias pelo menos 3 amostras")
    rng = random.Random(seed)
    rng.shuffle(uniq)
    n = len(uniq)
    n_train = max(1, round(ratios[0] * n))
    n_val = max(1, round(ratios[1] * n))
    n_train = min(n_train, n - 2)
    n_val = min(n_val, n - n_train - 1)
    return {"train": sorted(uniq[:n_train]),
            "val": sorted(uniq[n_train:n_train + n_val]),
            "test": sorted(uniq[n_train + n_val:])}


def assign_slices(slice_to_sample: dict[str, str], split: dict[str, list[str]]) -> dict[str, str]:
    """Mapeia cada fatia ao split da sua amostra."""
    where = {s: name for name in SPLITS for s in split[name]}
    return {sl: where[sample] for sl, sample in slice_to_sample.items()}
