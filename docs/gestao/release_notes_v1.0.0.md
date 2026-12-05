# Notas da versão v1.0.0

Primeira versão do controle financeiro do **Furo Delicado**, entregue no Projeto Integrador de Engenharia de Software (CEUB, 2026/2).

## O que está incluído

* Login com senha (hash), bloqueio por 5 tentativas erradas, proteção CSRF e cabeçalhos de segurança.
* Lançamento de atendimentos com vários itens (serviços e joias), forma de pagamento e quanto caiu na conta; a taxa da maquininha é a diferença entre o total e o valor recebido.
* Lançamento, edição e exclusão de saídas.
* Resumo do mês (entrou, saiu e lucro), com o mês por extenso no título.
* Faturamento por serviço e por categoria, mês a mês.
* Telas responsivas para celular e computador.
* Script de backup do banco com conferência (`backup_banco.py`).
* 48 testes automatizados, com cobertura de 93% do `app.py`, executados a cada push no GitHub Actions.
* Documentação em `docs/`: BPMN, requisitos, arquitetura e UML, protótipo, rastreabilidade, ADR-001 a ADR-005 e roteiro de retomada.

## Como executar

Veja a seção "Como executar" do `README.md` (Python 3.12 ou superior, `init_db.py`, `criar_usuario.py` e `flask --app app run`).

## Limitações conhecidas

* O sistema ainda não está hospedado na internet (ADR-005).
* A comissão e o fixo semanal da funcionária continuam sendo lançados à mão como saída.
* O resumo mostra só o mês atual (navegação entre meses fica para uma próxima versão).
* Não há log estruturado nem verificação de saúde.

## Para quem vai manter

Leia `docs/roteiro_retomada.md` e os ADRs em `docs/adr/`.
