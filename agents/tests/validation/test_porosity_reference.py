"""G-05 / REQ-003: porosidade com erro ≤ 2 p.p. em relação à referência do laboratório."""
import json
from pathlib import Path

import numpy as np
import pytest

from src.analysis.porosity import porosity

REF = Path(__file__).parent / "reference"


@pytest.mark.validation
def test_porosidade_contra_referencia():
    """REQ-003"""
    ref_file = REF / "porosity.json"
    if not ref_file.exists():
        pytest.fail("referência ausente: adicione tests/validation/reference/porosity.json e as máscaras")
    ref = json.loads(ref_file.read_text())
    for item in ref["samples"]:
        mask = np.load(REF / item["mask"])
        assert abs(porosity(mask) - item["porosity"]) <= 0.02, item["mask"]
