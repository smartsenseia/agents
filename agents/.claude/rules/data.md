---
paths:
  - "data/**"
  - "src/data/**"
---
# Regras de dados
- data/raw é somente leitura; derivados vão para data/processed/ com script reprodutível.
- Splits sempre via src/data/splits.py (por amostra).
- Normalização por amostra, não global (fatias 16-bit).
