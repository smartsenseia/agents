# Escopo do projeto
Versão 1.0 · Aprovado em: AAAA-MM-DD

## Objetivo
Segmentar coquinas em fatias microCT e calcular porosidade, de forma reprodutível.

## DENTRO do escopo
- IN-01 Segmentação semântica de fatias 2D microCT (3 classes: poro, matriz, bioclasto)
- IN-02 Cálculo de porosidade a partir das máscaras
- IN-03 Pipeline reprodutível de treino/avaliação em 1 GPU

## FORA do escopo (explicitamente)
- OUT-01 Segmentação 3D volumétrica
- OUT-02 Interface web/GUI
- OUT-03 Simulação de escoamento nos poros
- OUT-04 Treino distribuído multi-GPU

## Premissas
- A-01 Máscaras anotadas são a verdade de referência
## Restrições
- C-01 Uma GPU · C-02 Dados não saem do servidor da instituição
## Dependências
- D-01 Acesso ao dataset do laboratório
## Controle de mudanças
Qualquer item novo passa pela skill `/scope-change` e é registrado em `change-log.md`.
