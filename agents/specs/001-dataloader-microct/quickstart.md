# Cenários de validação: 001
1. `pytest -q tests/test_splits.py`, com todos passando
2. `python -c "from src.data.splits import split_by_sample; print(split_by_sample(['a','b','c','d','e','f','g','h','i','j'], seed=0))"`
   imprime 3 listas disjuntas
