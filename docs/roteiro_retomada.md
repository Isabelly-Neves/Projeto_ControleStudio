# Roteiro de retomada (handover)

Este roteiro permite que outra pessoa assuma o sistema **sem apoio oral**. Ele responde às Fichas 4, 8 e 10 do Caderno de Dinâmicas.

## 1. Primeiros 15 minutos: colocar o sistema para rodar

1. Instale o Python 3.12 ou superior e o Git.
2. Clone o repositório e siga a seção "Como executar" do `README.md`.
3. Crie o banco (`python init_db.py`) e o usuário (`python criar_usuario.py`).
4. Rode `flask --app app run` e entre em `http://127.0.0.1:5000`.
5. Rode `pytest -v`: os 39 testes devem passar. Se algum falhar, comece por aí.

## 2. Onde está cada coisa

| Preciso de | Onde |
|---|---|
| Entender as decisões | `docs/adr/` |
| Entender os requisitos e o que foi priorizado | `docs/requisitos_backlog.md` |
| Entender a estrutura do sistema e do banco | `docs/arquitetura_uml.md` e `schema.sql` |
| Ver qual teste protege cada requisito | `docs/rastreabilidade.md` |
| Ver o plano e o andamento | `docs/gestao/` e o quadro Kanban no GitHub Projects |

## 3. Configuração e segredos

* `SECRET_KEY` (ou `secret_key.txt`): assina a sessão. **Nunca** vai para o GitHub.
* `studio.db`: contém dados reais. **Nunca** vai para o GitHub (está no `.gitignore`).
* `PRODUCAO=1`: só com HTTPS.

## 4. Backup e restauração do banco

* **Backup:** com o sistema parado ou sem uso, copie o arquivo `studio.db` para um local seguro, com a data no nome (por exemplo `studio_2026-12-07.db`). Faça isso pelo menos uma vez por semana.
* **Restauração:** feche o sistema, guarde o `studio.db` atual com outro nome, copie o backup para `studio.db` e abra o sistema. Confira o resumo do mês.
* **Teste feito:** registrar aqui a data em que a restauração foi testada: ____/____/2026.

## 5. Como fazer mudanças com segurança

1. Abra uma issue descrevendo a mudança e coloque o cartão no quadro.
2. Crie uma branch, faça a alteração e escreva ou ajuste os testes.
3. Abra um pull request; o pipeline precisa ficar verde antes do merge.
4. Mudanças de comportamento ou de decisão estrutural pedem um novo ADR em `docs/adr/`.

## 6. Estado atual e pendências conhecidas

| Item | Situação |
|---|---|
| Hospedagem na internet | Adiada (ADR-005) |
| Comissão e fixo semanal da funcionária | Lançados à mão como saída; automação é atualização futura (usar `agendado_por`) |
| Navegação entre meses no resumo | Pendente (issue no quadro) |
| Menu no celular quebra em duas linhas | Melhoria registrada |
| Versão multiempresa (Lumina) | Fora do escopo |

## 7. Como saber que a release está disponível

A release v1.0.0 está disponível quando: o pipeline está verde, a tag `v1.0.0` existe em **Releases** no GitHub, o README permite executar o sistema em outra máquina e os documentos de `docs/` estão atualizados.
