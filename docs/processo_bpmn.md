# Processo de Negócio (BPMN) do Studio Furo Delicado

**Autora:** Isabelly Neves
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018. Cap. 2 (Processos de software) e Cap. 4 (Engenharia de requisitos).

---

## 1. Visão geral

O processo é descrito em duas visões:
1. **AS-IS (hoje):** o controle financeiro é feito no caderno.
2. **TO-BE (com o sistema):** o registro é feito no navegador, pelo celular ou pelo computador.

> **Entrega formal em BPMN:** os diagramas oficiais foram modelados no **Bizagi Modeler** e exportados para `docs/bpmn_as_is.png` e `docs/bpmn_to_be.png`. Os fluxogramas em Mermaid das seções 2 e 3 ficam como apoio de leitura no GitHub.

---

## 2. AS-IS: processo atual no caderno

![Diagrama BPMN AS-IS](bpmn_as_is.png)

*Figura 1: BPMN do processo atual (Bizagi Modeler). Projeto do Bizagi em `docs/bpmn/`.*


Hoje a proprietária anota no caderno **o valor que entrou** (o líquido, depois da taxa da maquininha). Por isso a taxa e o valor cobrado de cada serviço não ficam registrados.

```mermaid
flowchart TD
    Start(("Atendimento realizado")) --> A["Anotar o serviço e o valor que entrou"]
    A --> B["Guardar o registro no caderno"]
    B --> C["No fim do mês: somar as entradas na calculadora"]
    C --> D["Subtrair as saídas anotadas"]
    D --> E["Estimar o lucro"]
    E --> End(("Caixa conhecido de forma aproximada"))
```

Problemas do cenário atual: soma manual, risco de perda do caderno, taxa da maquininha invisível, valor cobrado por serviço desconhecido (não dá para ver o faturamento por serviço) e lucro só estimado.

---

## 3. TO-BE: processo com o sistema

![Diagrama BPMN TO-BE](bpmn_to_be.png)

*Figura 2: BPMN do processo com o sistema (Bizagi Modeler), com as raias Proprietária e Sistema.*


```mermaid
flowchart TD
    Start(("Acessar o sistema")) --> Auth["Informar usuário e senha"]
    Auth --> Valid{"Credenciais válidas e conta não bloqueada?"}
    Valid -- Não --> Auth
    Valid -- Sim --> Menu{"O que registrar ou consultar?"}

    Menu -- Atendimento --> At1["Escolher serviços e valores dos itens"]
    At1 --> At2["Informar forma de pagamento e quanto caiu na conta"]
    At2 --> At3{"Dados válidos? Recebido não passa do total"}
    At3 -- Não --> At1
    At3 -- Sim --> SaveAt[("Gravar atendimento e itens")]

    Menu -- Saída --> Sa1["Informar categoria, valor e descrição"]
    Sa1 --> Sa2{"Dados válidos?"}
    Sa2 -- Não --> Sa1
    Sa2 -- Sim --> SaveSa[("Gravar saída")]

    Menu -- Consultar --> Dash["Ver resumo do mês e faturamento por serviço"]
    SaveAt --> Dash
    SaveSa --> Dash
    Dash --> End(("Caixa e lucro do mês atualizados"))
```

Correções e edições (RF-08 e RF-09) acontecem a partir das listas de atendimentos e de saídas, e seguem as mesmas validações.

---

## 4. Regras de negócio

* **RN-01 (taxa da maquininha):** o sistema guarda o total dos itens e o valor que caiu na conta. A taxa é a diferença entre os dois. Se o campo ficar vazio, considera-se que não houve taxa. O valor recebido não pode ser maior que o total.
* **RN-02 (integridade):** nenhum atendimento é gravado sem ao menos um item válido e sem uma forma de pagamento válida.
* **RN-03 (entradas e faturamento):** o **resumo** do mês soma o que **caiu na conta** (valor líquido, depois da taxa) e subtrai as saídas. O **faturamento por serviço** soma o valor **cobrado** dos clientes (bruto, antes da taxa).
* **RN-04 (períodos):** o resumo mostra o mês corrente. O faturamento permite navegar para os meses anteriores.
* **RN-05 (comissão e fixo semanal da funcionária):** hoje são lançados à mão como saída. O cálculo automático está fora do escopo desta entrega.

---

## 5. Roteiro para montar o BPMN no Bizagi (ou similar)

1. Crie um **pool** "Studio Furo Delicado" com duas **raias**: "Proprietária" e "Sistema" (no AS-IS, só a raia "Proprietária").
2. **AS-IS:** evento de início "Atendimento realizado", as tarefas do fluxo da seção 2 (sem gateways, porque o fluxo é sequencial) e evento de fim "Caixa conhecido de forma aproximada".
3. **TO-BE:** tarefas da Proprietária (informar login, escolher itens, informar pagamento e quanto caiu na conta, consultar resumo) e do Sistema (validar credenciais, validar dados, gravar, calcular resumo e faturamento), com os gateways "Credenciais válidas?" e "Dados válidos?".
4. Exporte cada diagrama em PNG e salve em `docs/bpmn_as_is.png` e `docs/bpmn_to_be.png`.
5. Cite no README ou neste arquivo a ferramenta usada. Se usar outra (por exemplo bpmn.io), justifique que gera o mesmo artefato.
