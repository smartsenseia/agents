# Arquitetura (lida sob demanda)
- src/data/: carregamento e splits (feature 001)
- src/train/: treino (feature 002, a criar)
- src/analysis/: porosidade (feature 003)
- Fluxo: data/raw → splits → treino (GPU) → experiments/<run> → avaliação → relatório
