# Requisitos
| ID | Requisito | Escopo | Prioridade |
|---|---|---|---|
| REQ-001 | Gerar splits treino/val/teste por amostra, sem vazamento | IN-03 | Alta |
| REQ-002 | Segmentar fatias em 3 classes | IN-01 | Alta |
| REQ-003 | Calcular porosidade por amostra | IN-02 | Alta |
| REQ-004 | Registrar config, seed e commit de cada run | IN-03 | Média |

## Requisitos não funcionais
| ID | Requisito |
|---|---|
| NFR-001 | Uma época em < 2 min na workstation |
| NFR-002 | Resultados reprodutíveis (desvio entre seeds ≤ 0,02 IoU) |
