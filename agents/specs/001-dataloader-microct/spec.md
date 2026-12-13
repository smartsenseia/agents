---
id: 001
status: draft        # draft → clarified → approved → implemented
requirements: [REQ-001, REQ-004]
scope_items: [IN-03]
---
# Feature: Dataloader microCT

## Escopo da feature
- Dentro: leitura de fatias TIFF 16-bit, split por amostra, augmentations básicas
- Fora: cache em disco, formatos DICOM, volumes 3D

## Histórias de usuário (priorizadas)
### US1 (P1): Como pesquisador, quero gerar splits sem vazamento entre amostras
**Critérios de aceite**
- Dado um dataset com N amostras, Quando gero os splits, Então nenhuma amostra aparece em dois splits
- Dada a mesma seed, Quando gero os splits duas vezes, Então o resultado é idêntico

### US2 (P2): Como pesquisador, quero carregar fatias normalizadas por amostra
**Critérios de aceite**
- Dada uma fatia 16-bit, Quando carrego, Então os valores ficam em [0, 1] normalizados pela amostra

## Requisitos funcionais
- FR-001 O sistema DEVE dividir amostras em treino/val/teste nas proporções configuradas (±1 amostra)
- FR-002 O sistema DEVE ser determinístico dada a seed
- FR-003 O sistema DEVE registrar a lista de amostras de cada split no diretório da run

## Requisitos não funcionais
- NFR-001 Carregar uma época em < 2 min na workstation

## Casos de borda
- Menos de 3 amostras; proporções que não somam 1

## Critérios de sucesso
- SC-001 Zero sobreposição de amostras entre splits em 100% das execuções de teste

## Clarifications

## [NEEDS CLARIFICATION]
- Qual a proporção padrão: 70/15/15 ou 80/10/10?
