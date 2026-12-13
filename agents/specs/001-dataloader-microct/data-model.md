# Modelo de dados: 001
- **Amostra**: id (str), caminho, n_fatias
- **Fatia**: id (str), amostra_id, caminho_imagem, caminho_mascara
- **Split**: nome (train|val|test), lista de amostra_id
- **Run**: id, seed, config, commit, splits
