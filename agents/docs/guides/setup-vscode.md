# Setup do VS Code para operar este projeto com o Claude Code

Passo a passo para deixar a máquina pronta: VS Code, extensões, devcontainer (ambiente
isolado, obrigatório para o YOLO mode), Claude Code e ferramentas de linha de comando.
Depois deste guia, siga `docs/guides/comandos-claude-code.txt` a partir da FASE 1.

---

## 1. Pré-requisitos do sistema

| Item | Linux | Windows | macOS |
|---|---|---|---|
| Git | `sudo apt install git` | Git for Windows | `xcode-select --install` |
| Docker | Docker Engine + plugin compose | Docker Desktop **com backend WSL2** | Docker Desktop |
| WSL2 | n/a | `wsl --install` (PowerShell admin) e reinicie | n/a |
| GPU (opcional, só na workstation) | Driver NVIDIA + **NVIDIA Container Toolkit** | Driver NVIDIA com suporte a WSL | n/a |

Verifique:
```bash
git --version
docker run --rm hello-world
# GPU (opcional):
docker run --rm --gpus all nvidia/cuda:12.4.0-base-ubuntu22.04 nvidia-smi
```

> **Windows:** clone o repositório **dentro do WSL** (ex.: `~/projetos/meu-projeto`), não em
> `C:\`. Isso evita lentidão e problemas de permissão e de fim de linha nos scripts `.sh`.

## 2. Instalar o VS Code
- Baixe em https://code.visualstudio.com e instale.
- Habilite o comando `code` no terminal:
  - macOS: Command Palette → "Shell Command: Install 'code' command in PATH"
  - Linux e Windows: já vem habilitado pelo instalador

## 3. Extensões

### Essenciais
| Extensão | ID | Para quê |
|---|---|---|
| Claude Code for VS Code | `anthropic.claude-code` | Painel do Claude no editor, diffs inline, mesma sessão do CLI |
| Dev Containers | `ms-vscode-remote.remote-containers` | Abrir o projeto dentro do container isolado |
| Python | `ms-python.python` | Interpretador, debug, testes |
| Pylance | `ms-python.vscode-pylance` | Autocompletar e checagem de tipos |
| Ruff | `charliermarsh.ruff` | Lint e formatação (as mesmas regras dos hooks) |
| GitHub Pull Requests | `github.vscode-pull-request-github` | Revisar os PRs das rotinas (Ralph noturno, review) |
| YAML | `redhat.vscode-yaml` | Editar 08-goals.yaml, routines.yaml, ownership.yaml |

### Recomendadas
| Extensão | ID | Para quê |
|---|---|---|
| Jupyter | `ms-toolsai.jupyter` | Notebooks de análise exploratória |
| Docker | `ms-azuretools.vscode-docker` | Ver containers e imagens |
| GitLens | `eamodio.gitlens` | Histórico, tags de checkpoint, blame |
| Even Better TOML | `tamasfe.even-better-toml` | pyproject.toml |

### Conforme o seu cenário
| Extensão | ID | Quando |
|---|---|---|
| WSL | `ms-vscode-remote.remote-wsl` | Windows |
| Remote - SSH | `ms-vscode-remote.remote-ssh` | Editar no notebook e rodar na workstation com GPU |

Instalação de uma vez pelo terminal:
```bash
for e in anthropic.claude-code ms-vscode-remote.remote-containers ms-python.python \
         ms-python.vscode-pylance charliermarsh.ruff github.vscode-pull-request-github \
         redhat.vscode-yaml ms-toolsai.jupyter ms-azuretools.vscode-docker \
         eamodio.gitlens tamasfe.even-better-toml; do code --install-extension "$e"; done
```
O projeto também traz `.vscode/extensions.json`: ao abrir a pasta, o VS Code oferece
"Instalar extensões recomendadas".

## 4. Abrir o projeto no devcontainer
1. Extraia o zip e crie o repositório:
   ```bash
   cd meu-projeto
   git init && git add -A && git commit -m "scaffold inicial"
   ```
2. `code .`
3. Quando aparecer "Reopen in Container", aceite. Ou use a Command Palette:
   **Dev Containers: Reopen in Container**.
4. O primeiro build demora alguns minutos. Ele instala Python, Claude Code, uv, Spec Kit e gh,
   roda `.claude/cloud/setup.sh` e ativa o pre-commit.
5. Confira no terminal integrado (que já está dentro do container):
   ```bash
   claude --version && specify --help | head -3 && gh --version | head -1 && pytest -q
   ```

> **GPU no container:** em `.devcontainer/devcontainer.json`, descomente `"--gpus=all"` em
> `runArgs` e rode **Dev Containers: Rebuild Container**.
>
> **Firewall:** o container só acessa a API da Anthropic, o GitHub, o PyPI/npm e o marketplace do
> VS Code. Se algo legítimo falhar, adicione o domínio em `.devcontainer/init-firewall.sh`, ou
> defina `"FIREWALL_DISABLED": "1"` em `containerEnv` e reconstrua.
>
> **data/raw:** entra no container como somente leitura. Coloque os dados na pasta `data/raw/`
> do host antes de abrir o container.

## 5. Login e configuração do Claude Code
1. No terminal integrado: `claude` e depois `/login` (conta Claude Pro/Max/Team/Enterprise).
   A configuração fica num volume do Docker e sobrevive a rebuilds.
2. Painel do Claude no VS Code: clique no ícone do Claude na barra lateral ou na barra de
   título do editor, ou use a Command Palette → "Claude Code". O painel e o CLI no terminal
   compartilham a mesma configuração, CLAUDE.md, skills, agentes e hooks do projeto.
3. Na primeira sessão, confirme a confiança na pasta. Sem isso, hooks e `/goal` não rodam.
4. Configuração de usuário recomendada (`~/.claude/settings.json` dentro do container):
   ```json
   { "teammateMode": "auto" }
   ```
5. **YOLO mode na extensão:** o bypass de permissões no painel do VS Code exige ligar a opção
   **"Allow dangerously skip permissions"** nas configurações da extensão Claude Code
   (Settings → Extensions → Claude Code). Ligue **somente dentro do devcontainer**. No terminal,
   use `scripts/launch/claude-session.sh`, que já faz isso com segurança.

## 6. Ferramentas de linha de comando (dentro do container)
```bash
gh auth login                       # GitHub CLI (PRs, labels)
gh label create spec:draft --color FBCA04 --description "Issue a ser convertida em spec"
# … demais labels em .github/labels.yml
specify init . --ai claude          # veja o aviso no README antes (pode sobrescrever .specify/)
```
Plugins (dentro de uma sessão `claude`):
```
/plugin marketplace add mksglu/context-mode
/plugin install context-mode@context-mode
/plugin install ralph-loop@claude-plugins-official
```
MCPs: o `.mcp.json` já declara `github` (exige `export GITHUB_TOKEN=...`) e `context7`.
Remova o que não usar.

## 7. Como usar o VS Code no dia a dia
| Ação | Onde |
|---|---|
| Conversar com o Claude e ver diffs | Painel do Claude (extensão) |
| Ralph, `/goal` headless, watchers | Terminal integrado ou Run Task (`Ctrl+Shift+P` → "Tasks: Run Task") |
| Agent teams em painéis | Terminal integrado → `tmux new -s projeto` → `scripts/launch/claude-session.sh` |
| Testes | Aba Testing (pytest já configurado) |
| PRs das rotinas na nuvem | Aba GitHub Pull Requests |
| Checkpoints | GitLens → Tags (`checkpoint/*`) |

Tasks prontas em `.vscode/tasks.json`: abrir sessão (lançador), Ralph loop, metas,
/goal headless, sincronizar contexto, rastreabilidade, checkpoint manual e testes.

## 8. Workstation com GPU acessada de outro computador
1. Instale **Remote - SSH** no computador onde você edita.
2. Command Palette → **Remote-SSH: Connect to Host** → workstation.
3. Já conectado, abra a pasta do projeto e use **Reopen in Container**. O container roda na
   workstation, com GPU, e você edita remotamente.
4. Treinos longos: rode dentro do `tmux` para sobreviver à desconexão.

## 9. Rotinas na nuvem (não dependem do VS Code)
Configure em https://claude.ai/code/routines ou com `/schedule` no terminal. Elas rodam com o
computador desligado. Detalhes em `.claude/cloud/routines.yaml` e na FASE 7 do guia de comandos.

## 10. Problemas comuns
| Sintoma | Causa provável | Solução |
|---|---|---|
| Hooks não rodam | Pasta não confiada, ou `.sh` sem permissão de execução | Confirme a confiança; `find . -name "*.sh" -exec chmod +x {} +` |
| `bad interpreter: /bin/bash^M` | Fim de linha CRLF (Windows) | `.gitattributes` já força LF; rode `git add --renormalize .` e clone dentro do WSL |
| Extensão não encontra o `claude` | Painel aberto fora do container | Reabra em container; o CLI está em `/home/dev/.local/bin` |
| Bypass não aparece no Shift+Tab | Sessão não foi aberta pelo lançador | Use `scripts/launch/claude-session.sh` (ou ligue a opção da extensão, item 5.5) |
| `pip`/`npm`/MCP falha no container | Firewall | Adicione o domínio em `init-firewall.sh` ou desligue com `FIREWALL_DISABLED=1` |
| Agent teams não aparecem | Variável desligada | `"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"` em `.claude/settings.json` |
| GPU não aparece no container | Falta `--gpus=all` ou o NVIDIA Container Toolkit | Item 4; teste com `nvidia-smi` dentro do container |
| `/schedule` desconhecido | Login por API key, não por conta claude.ai | `/login` com a conta; remova `ANTHROPIC_API_KEY` do ambiente |

> Claude Code, a extensão e o Spec Kit mudam com frequência. Se uma opção tiver outro nome na
> sua versão, consulte a documentação oficial (code.claude.com/docs) ou `/help`.
