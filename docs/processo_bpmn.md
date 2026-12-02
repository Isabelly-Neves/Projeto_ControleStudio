# Processo de Negócio (BPMN) — Studio Furo Delicado

**Autora:** Isabelly Neves  
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018 — Cap. 2 (Processos de software) e Cap. 4 (Engenharia de requisitos).

---

## 1. Visão Geral do Processo

Este documento descreve a modelagem do fluxo operacional e financeiro do studio **Furo Delicado** em duas visões:
1. **AS-IS (Cenário Atual):** Registro manual em caderno físico, sujeito a perdas, erros de soma e ausência de visibilidade sobre taxas de maquininha e lucro líquido.
2. **TO-BE (Cenário Proposto com o Sistema):** Registro digital responsivo via navegador (celular ou computador), com cálculo automático de totais, taxas de cartão e consolidação mensal.

> **Nota sobre entrega visual:** Caso utilize o **Bizagi Modeler**, exporte os diagramas abaixo como PNG/SVG (`docs/bpmn_as_is.png` e `docs/bpmn_to_be.png`). Os diagramas em Mermaid abaixo são renderizados nativamente pelo GitHub.

---

## 2. Diagrama AS-IS (Processo Atual no Caderno)

```mermaid
flowchart TD
    Start((Início: Atendimento Realizado)) --> A[Anotar serviço e valor no caderno]
    A --> B{Pagamento em Cartão?}
    B -- Sim --> C[Anotar valor bruto sem descontar taxa]
    B -- Não --> D[Anotar valor recebido]
    C --> E[Guardar comprovante de papel]
    D --> E
    E --> F[Ao fim do mês: somar entradas manualmente na calculadora]
    F --> G[Subtrair saídas anotadas avulsas]
    G --> H[Calcular lucro aproximado]
    H --> End((Fim: Visão imprecisa do caixa))
```

---

## 3. Diagrama TO-BE (Processo com o Sistema Web)

```mermaid
flowchart TD
    Start((Início: Acesso ao Sistema)) --> Auth[Realizar Login com Usuário e Senha]
    Auth --> Valid{Credenciais Válidas?}
    Valid -- Não --> Block{5 tentativas erradas?}
    Block -- Sim --> Lock[Bloquear conta temporariamente - RF-03]
    Block -- Não --> Auth
    Valid -- Sim --> Menu{Qual operação registrar?}

    Menu -- Atendimento --> At1[Selecionar cliente/serviços e valores - RF-05]
    At1 --> At2[Informar forma de pagamento e valor líquido recebido]
    At2 --> At3[Sistema calcula taxa da maquininha automaticamente - RF-06]
    At3 --> At4[Validar campos e Token CSRF - RF-04 / RF-07]
    At4 --> SaveAt[(Salvar Atendimento e Itens no SQLite)]

    Menu -- Saída / Despesa --> Sa1[Informar descrição, categoria e valor - RF-09]
    Sa1 --> Sa2[Validar campos e Token CSRF]
    Sa2 --> SaveSa[(Salvar Saída no SQLite)]

    SaveAt --> Dash[Consultar Resumo Mensal e Faturamento por Categoria - RF-10 / RF-11]
    SaveSa --> Dash
    Dash --> End((Fim: Caixa e Lucro Atualizados))
```

---

## 4. Regras de Negócio Mapeadas

* **RN-01 (Taxa da Maquininha):** Toda venda no cartão registra o valor total cobrado e o valor líquido depositado na conta; a diferença é contabilizada automaticamente como custo financeiro (taxa).
* **RN-02 (Integridade de Lançamentos):** Nenhum atendimento é gravado sem pelo menos um item válido e forma de pagamento definida.
* **RN-03 (Segregação de Período):** O resumo financeiro filtra entradas e saídas estritamente pelo mês/ano selecionado, evitando distorções de saldo.
