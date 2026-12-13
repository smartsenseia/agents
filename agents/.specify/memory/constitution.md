# Constituição do Projeto
Versão 1.0 · Ratificada em AAAA-MM-DD · Emendas só com ADR + registro em project/change-log.md

## Princípios
I.   **Spec antes de código.** Nenhum código em `src/` sem spec com `status: approved`.
II.  **Test-first.** Testes escritos e falhando antes da implementação.
III. **Dados brutos imutáveis.** `data/raw/` é somente leitura; derivados são reprodutíveis.
IV.  **Sem vazamento.** Splits sempre por amostra/poço, nunca por fatia.
V.   **Reprodutibilidade.** Toda run registra seed, config e commit; métricas reportadas com ≥ 3 seeds.
VI.  **Simplicidade.** Nenhuma dependência nova sem ADR justificando.
VII. **Escopo.** Nada fora de `project/01-scope.md` sem registro em `project/change-log.md`.
VIII.**Verificação independente.** "Pronto" é declarado pelo goal-auditor, não por quem implementou.

## Gates (checados no plan.md → "Constitution Check")
| Gate | Pergunta | Bloqueia se |
|---|---|---|
| G-I | A spec está approved? | não |
| G-II | Há testes listados antes das tarefas de implementação? | não |
| G-IV | O plano descreve o split por amostra? | não (quando há dados) |
| G-VI | Há dependência nova? | sim e sem ADR |
| G-VII | Todo item mapeia para um IN-xx? | algum não mapeia |
