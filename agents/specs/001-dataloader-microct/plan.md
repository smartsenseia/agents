# Plano: 001-dataloader-microct

## Resumo técnico
Módulo `src/data/` com `splits.py` (split por amostra) e `dataset.py` (leitura e normalização).

## Constitution Check
| Gate | Status | Justificativa |
|---|---|---|
| G-I spec approved | ☐ | aguardando aprovação |
| G-II test-first | ☑ | T002, T003 antes de T004 |
| G-IV split por amostra | ☑ | ADR-0002 |
| G-VI dependências | ☑ | tifffile (ADR a criar se aprovado) |
| G-VII escopo | ☑ | IN-03 |

## Arquivos afetados
- src/data/splits.py · src/data/dataset.py · tests/test_splits.py · tests/test_dataset.py
