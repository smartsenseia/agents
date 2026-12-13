---
name: paper-figures
description: Padrão para figuras de artigo e relatório (tamanho, fontes, cores, formato). Use ao gerar qualquer figura em docs/figures/.
---
- Um script por figura: docs/figures/<nome>.py que lê de experiments/ e salva <nome>.png (300 dpi) e <nome>.pdf.
- Largura: 1 coluna = 8,5 cm; 2 colunas = 17,5 cm. Fonte 8–9 pt.
- Paleta acessível a daltônicos; mesma cor para a mesma classe em todas as figuras
  (poro, matriz, bioclasto).
- Eixos com unidade; barras de erro = desvio entre seeds; legenda sem caixa.
- Nada de título dentro da figura (vai na legenda do artigo).
