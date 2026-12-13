"""Cálculo de porosidade (REQ-003)."""
from __future__ import annotations

import numpy as np


def porosity(mask: np.ndarray, pore_label: int = 0) -> float:
    """Fração de pixels rotulados como poro."""
    return float((np.asarray(mask) == pore_label).mean())
