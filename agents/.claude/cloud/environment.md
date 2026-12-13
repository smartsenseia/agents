# Ambiente de nuvem das rotinas: sdd-python
- Setup script: conteúdo de `.claude/cloud/setup.sh`
- Rede: Limited + "Allow package managers"
- Domínios extras: (nenhum por enquanto)
- Network secrets (apenas os NOMES; valores ficam no claude.ai):
  - (ex.) HF_TOKEN
- Observações:
  - Sem GPU: tarefas [GPU] são puladas pelas rotinas.
  - Regras "ask" em .claude/settings.json (git reset --hard, git clean) fazem a rotina parar
    e esperar; as skills de rotina não usam esses comandos.
