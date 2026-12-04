# Mapa de Requisitos e Backlog Priorizado (MoSCoW)

**Autora:** Isabelly Neves
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018. Cap. 4 (Engenharia de requisitos: elicitação, especificação e priorização).

---

## 1. Modelo de desenvolvimento adotado

O projeto adota uma **abordagem híbrida**:
* **Planejamento por marcos:** TAP, EAP, cronograma e riscos, para cumprir as datas da disciplina.
* **Entrega incremental:** o backlog é priorizado por valor (MoSCoW) e acompanhado em um quadro Kanban com limite de trabalho em andamento (WIP ≤ 2), validando o núcleo financeiro com a dona do studio.

---

## 2. Backlog priorizado

* **M (Must):** obrigatório para o MVP e para a release v1.0.
* **S (Should):** importante, mas não impede a operação básica.
* **C (Could):** desejável se houver folga.
* **W (Won't):** fora desta entrega, registrado para evolução futura.

| ID | História / requisito | Prioridade | Critério de aceitação | Status e evidência |
|---|---|---|---|---|
| RF-01 | Como proprietária, quero entrar com usuário e senha para proteger os dados financeiros. | M | Rotas protegidas redirecionam para `/login`; a senha é verificada por hash. | Concluído (`test_login.py`) |
| RF-02 | Como sistema, devo recusar senha incorreta ou usuário inexistente sem abrir sessão. | M | Mensagem genérica de erro e nenhuma sessão criada. | Concluído (`test_login.py`) |
| RF-03 | Como sistema, devo bloquear a conta após 5 tentativas erradas seguidas. | M | Após 5 erros, a conta fica bloqueada por 15 minutos, mesmo com a senha correta. | Concluído (`test_login.py`) |
| RF-04 | Como sistema, devo exigir token CSRF em todo POST e enviar cabeçalhos de segurança. | M | POST sem token retorna 400; respostas incluem `X-Frame-Options`, `X-Content-Type-Options` e `Cache-Control: no-store`. | Concluído (`test_login.py`) |
| RF-05 | Como proprietária, quero lançar um atendimento com vários serviços e joias e ver o total somado. | M | O total é a soma exata dos itens. | Concluído (`test_atendimentos.py`) |
| RF-06 | Como proprietária, quero informar quanto caiu na conta para o sistema considerar a taxa da maquininha. | M | Taxa = total menos recebido; campo vazio significa sem taxa; recebido maior que o total é recusado. | Concluído (`test_atendimentos.py`) |
| RF-07 | Como sistema, devo recusar entradas inválidas (sem itens, valor zero ou negativo, forma de pagamento inválida) sem gravar nada. | M | Mensagem de erro clara e nenhum registro criado. | Concluído (`test_atendimentos.py`) |
| RF-08 | Como proprietária, quero editar e apagar atendimentos. | M | A edição troca os itens antigos pelos novos; apagar remove o atendimento e seus itens. | Concluído (`test_atendimentos.py`) |
| RF-09 | Como proprietária, quero lançar, editar e apagar saídas. | M | Saída gravada com data, categoria e valor válido em centavos. | Concluído (`test_saidas.py`) |
| RF-10 | Como proprietária, quero ver o resumo do mês com o que entrou, o que saiu e o lucro. | M | Considera só o mês corrente; sem lançamentos mostra R$ 0,00. | Concluído (`test_resumo_faturamento.py`) |
| RF-11 | Como proprietária, quero ver o faturamento por serviço e por categoria, mês a mês. | M | Soma por serviço e categoria, com percentual e navegação entre meses. | Concluído (`test_resumo_faturamento.py`) |
| RF-12 | Como proprietária, quero digitar e ver valores no padrão brasileiro (R$ 1.250,00 e dd/mm/aaaa). | M | Conversão interna para centavos inteiros. | Concluído (`test_calculos.py`) |
| RNF-01 | Como proprietária, quero usar o sistema no celular e no computador sem quebra de layout. | S | Telas principais usáveis em 393 px (emulação de iPhone 16) e em desktop, sem rolagem horizontal. | Concluído (prints em `docs/prints/`) |
| RNF-02 | Como mantenedora, quero testes automáticos rodando a cada push. | S | 39 testes passando no GitHub Actions, com cobertura de 92% do `app.py`. | Concluído (Actions #3) |
| RNF-03 | Como proprietária, quero o sistema publicado na internet, acessível de qualquer lugar. | W | Endereço acessível por HTTPS, com `PRODUCAO=1`. | Fora do escopo (atualização futura, ver ADR-005) |
| RNF-04 | Como proprietária, quero cópia de segurança do banco, para não perder os dados. | S | Procedimento de backup (cópia do `studio.db`) e de restauração descrito no roteiro de retomada e testado. | Pendente |
| RF-13 | Como proprietária, quero exportar o relatório do mês em PDF ou CSV. | C | Arquivo com o resumo do período. | Backlog futuro |
| RF-14 | Como proprietária, quero o cálculo automático da comissão e do fixo semanal da funcionária. | W | Regra automatizada a partir do campo `agendado_por`. Hoje é lançada à mão como saída. | Fora do escopo (atualização futura) |
| RF-15 | Versão multiempresa para outros estúdios (projeto Lumina). | W | Cadastro e isolamento de várias empresas. | Fora do escopo (evolução futura) |
