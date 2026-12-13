"""Testes de split por amostra. Requisitos: REQ-001 (sem vazamento), REQ-004 (reprodutível)."""
import pytest

from src.data.splits import assign_slices, split_by_sample

SAMPLES = [f"a{i:02d}" for i in range(20)]


def test_sem_sobreposicao_entre_splits():
    """REQ-001: nenhuma amostra em dois splits."""
    s = split_by_sample(SAMPLES, seed=0)
    assert not (set(s["train"]) & set(s["val"]))
    assert not (set(s["train"]) & set(s["test"]))
    assert not (set(s["val"]) & set(s["test"]))
    assert sorted(s["train"] + s["val"] + s["test"]) == sorted(SAMPLES)


def test_deterministico_dada_a_seed():
    """REQ-004: mesma seed, mesmo resultado."""
    assert split_by_sample(SAMPLES, seed=3) == split_by_sample(SAMPLES, seed=3)


def test_proporcoes_aproximadas():
    s = split_by_sample(SAMPLES, ratios=(0.7, 0.15, 0.15), seed=1)
    assert abs(len(s["train"]) - 14) <= 1


def test_fatias_herdam_split_da_amostra():
    """REQ-001: fatias da mesma amostra nunca se separam."""
    s = split_by_sample(SAMPLES, seed=0)
    slices = {f"{a}_z{z}": a for a in SAMPLES for z in range(3)}
    m = assign_slices(slices, s)
    for a in SAMPLES:
        assert len({m[f"{a}_z{z}"] for z in range(3)}) == 1


def test_proporcoes_invalidas():
    with pytest.raises(ValueError):
        split_by_sample(SAMPLES, ratios=(0.5, 0.2, 0.2))
