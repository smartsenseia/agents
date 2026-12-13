"""REQ-003: cálculo de porosidade."""
import numpy as np

from src.analysis.porosity import porosity


def test_porosidade_simples():
    """REQ-003"""
    m = np.array([[0, 1], [2, 0]])
    assert porosity(m) == 0.5
