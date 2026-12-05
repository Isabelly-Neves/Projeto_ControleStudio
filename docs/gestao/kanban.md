# Quadro Kanban e acompanhamento

**Autora:** Isabelly Neves
**Ferramenta:** GitHub Projects, quadro "Controle Studio · Kanban" (`https://github.com/users/Isabelly-Neves/projects/` + número do projeto)
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018. Cap. 23 (acompanhar o progresso) e Cap. 24.4 (revisão antes do check-in).

## Como o quadro funciona

* **Colunas:** A Fazer, Fazendo, Em Revisão e Feito.
* **Limite de trabalho em andamento (WIP):** no máximo 2 cartões em Fazendo e 2 em Em Revisão.
* **Campos:** Pontos (esforço relativo) e Prazo.
* **Rótulos:** `bug`, `melhoria`, `testes`, `documentation` e `fora do escopo`.
* **Vínculo com o repositório:** cada cartão é uma issue do repositório. Commits e pull requests citam a issue (`Fixes #n`), e o quadro move o cartão para Feito quando ela fecha.
* **Escopo da conta:** os cartões com o rótulo `fora do escopo` e as melhorias futuras não entram nos pontos.

## Prints do quadro

| Data | Quadro (colunas) | Tabela agrupada por status |
|---|---|---|
| 02/12/2026 | `kanban/2026-12-02_quadro.png` | `kanban/2026-12-02_tabela.png` |

## Pontos por dia (base do burndown, A09)

| Data | Escopo total | Feito | Restante | Observação |
|---|---|---|---|---|
| 02/12/2026 | 57 | 15 | 42 | Quadro criado; BPMN em andamento (conferir no quadro) |
| 03/12/2026 | 54 | 25 | 29 | Hospedagem (#5) saiu do escopo (3 pontos) |
| 04/12/2026 | 54 | 43 | 11 | Bug do título (#13) e testes das listas (#16) concluídos; Fichas (#12) em revisão |
| 05/12/2026 | | | | |
| 06/12/2026 | | | | |

Atualize uma linha ao fim de cada sessão de trabalho, com os números da tabela do quadro.
