# Tarefas: 001-dataloader-microct
Legenda: [P] paralelizável · [US#] história · [GPU] exige GPU

## Fase 1: Setup
- [X] T001 Criar estrutura src/data/

## Fase 2: US1 (P1) Splits sem vazamento
- [X] T002 [P] [US1] Teste: nenhuma amostra em dois splits (tests/test_splits.py)
- [X] T003 [P] [US1] Teste: determinismo dada a seed (tests/test_splits.py)
- [X] T004 [US1] Implementar split_by_sample() em src/data/splits.py (depende T002, T003)

## Checkpoint US1: quickstart cenário 1 passa

## Fase 3: US2 (P2) Leitura normalizada
- [ ] T005 [P] [US2] Teste: normalização por amostra em [0,1] (tests/test_dataset.py)
- [ ] T006 [US2] Implementar dataset.py (depende T005)
- [ ] T007 Registrar splits no diretório da run (FR-003, REQ-004)
