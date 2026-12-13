# ADR-0002: Split por amostra, nunca por fatia
Status: aceito · Data: AAAA-MM-DD
## Contexto
Fatias da mesma amostra são altamente correlacionadas; split por fatia vaza informação.
## Decisão
Todos os splits são feitos no nível de amostra (`src/data/splits.py`).
## Consequências
Menos amostras de validação; métricas mais honestas.
