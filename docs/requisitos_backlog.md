# Mapa de Requisitos e Backlog Priorizado (MoSCoW)

**Autora:** Isabelly Neves  
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018 — Cap. 4 (Engenharia de requisitos: elicitação, especificação e priorização).

---

## 1. Modelo de Desenvolvimento Adotado

O projeto adota uma **abordagem híbrida (iterativa e incremental com marcos fixos)**, combinando:
* **Planejamento estruturado** (TAP, EAP, cronograma e matriz de riscos) para atender às datas acadêmicas da disciplina.
* **Entregas incrementais priorizadas por valor** (MoSCoW e quadro Kanban com limite WIP ≤ 2), permitindo validar rapidamente o núcleo financeiro com a dona do studio.

---

## 2. Backlog Priorizado (Técnica MoSCoW)

* **M (Must Have):** Obrigatório para o funcionamento mínimo viável (MVP) e entrega da Release v1.0.
* **S (Should Have):** Importante, agrega alto valor de usabilidade e qualidade, mas não impede a operação básica.
* **C (Could Have):** Desejável se houver folga no cronograma.
* **W (Won't Have):** Explicitamente fora do escopo desta release (documentado para evolução futura).

| ID | História / Requisito | Prioridade | Critério de Aceitação | Status / Evidência |
|---|---|---|---|---|
| **RF-01** | Como proprietária, quero fazer login com senha para proteger os dados financeiros do studio. | **M** | Rotas protegidas redirecionam para `/login`; senha validada via hash seguro. | Concluído (`test_login.py`) |
| **RF-02** | Como sistema, devo recusar senhas incorretas ou usuários inexistentes sem abrir sessão. | **M** | Mensagem genérica de erro exibida e sessão não criada. | Concluído (`test_login.py`) |
| **RF-03** | Como sistema, devo bloquear o acesso após 5 tentativas falhas consecutivas de login. | **M** | Na 6ª tentativa, acesso bloqueado mesmo com senha correta. | Concluído (`test_login.py`) |
| **RF-04** | Como sistema, devo exigir token CSRF em todos os formulários POST e enviar cabeçalhos de segurança. | **M** | Requisição POST sem token retorna erro 400/403; respostas incluem `X-Frame-Options` e `X-Content-Type-Options`. | Concluído (`test_seguranca.py`) |
| **RF-05** | Como proprietária, quero registrar um atendimento com múltiplos serviços/joias somando o total automaticamente. | **M** | Valor total do atendimento equivale à soma exata dos itens vinculados. | Concluído (`test_atendimentos.py`) |
| **RF-06** | Como proprietária, quero informar o valor líquido recebido na maquininha para o sistema calcular a taxa. | **M** | `taxa = total - recebido`; se `recebido` vazio, `taxa = 0`; recusa se `recebido > total`. | Concluído (`test_atendimentos.py`) |
| **RF-07** | Como sistema, devo validar entradas inválidas (sem itens, valor negativo/zero, pagamento inválido) sem gravar dados. | **M** | Formulário rejeita dados inválidos com feedback claro e mantém integridade do banco. | Concluído (`test_atendimentos.py`) |
| **RF-08** | Como proprietária, quero editar ou excluir atendimentos lançados com atualização automática dos itens. | **M** | Edição substitui itens antigos; exclusão remove atendimento e itens em cascata. | Concluído (`test_atendimentos.py`) |
| **RF-09** | Como proprietária, quero lançar, validar e excluir saídas (despesas do studio). | **M** | Saídas gravadas com data, categoria e valor válido em centavos. | Concluído (`test_saidas.py`) |
| **RF-10** | Como proprietária, quero visualizar o resumo mensal com total de entradas, saídas e lucro líquido. | **M** | Cálculos isolados por mês/ano; meses vazios exibem `R$ 0,00` sem erro. | Concluído (`test_relatorios.py`) |
| **RF-11** | Como proprietária, quero ver o faturamento agrupado por serviço e por categoria para saber o que dá mais retorno. | **M** | Agrupamento preciso somando itens por nome de serviço e categoria. | Concluído (`test_relatorios.py`) |
| **RF-12** | Como proprietária, quero digitar e visualizar valores no padrão brasileiro (`R$ 1.250,00` e `dd/mm/aaaa`). | **M** | Conversão interna para centavos inteiros evitando erros de ponto flutuante. | Concluído (`test_calculos.py`) |
| **RNF-01** | Como proprietária, quero acessar o sistema pelo celular e pelo computador sem quebra de layout. | **S** | Telas principais navegáveis em viewport mobile (375px) e desktop (1366px) sem scroll horizontal. | Em revisão (prints) |
| **RNF-02** | Como mantenedor, quero suíte de testes automatizados rodando em pipeline CI a cada push. | **S** | 39 testes `pytest` passando no GitHub Actions com cobertura >= 90% em `app.py`. | Concluído (Actions #3) |
| **RF-13** | Como proprietária, quero exportar o relatório mensal em PDF/CSV para enviar ao contador. | **C** | Geração de arquivo estruturado com resumo do período. | Backlog futuro |
| **RF-14** | Como proprietária, quero cálculo automático de comissão e fixo semanal da funcionária. | **W** | Regra automatizada a partir do campo `agendado_por` (atualmente lançado como saída manual). | Fora do escopo (v2.0) |
| **RF-15** | Versão multiempresa comercializável para outros estúdios (*Projeto Lumina*). | **W** | Isolamento de tenants e cadastro de múltiplas empresas. | Fora do escopo (futuro) |
