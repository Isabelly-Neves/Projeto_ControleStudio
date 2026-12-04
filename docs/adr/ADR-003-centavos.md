# ADR-003: valores monetários em centavos inteiros

* **Status:** aceita
* **Data:** 22/10/2026 (registrada em 03/12/2026)

## Contexto e problema
O sistema soma, subtrai e compara valores em reais. Números de ponto flutuante podem gerar diferenças de centavos, o que é inaceitável em um controle financeiro.

## Decisão
Guardar todos os valores como **inteiros em centavos** (`INTEGER`), convertendo para reais só na entrada (`reais_para_centavos`) e na exibição (`brl` e `centavos_para_reais`).

## Alternativas analisadas
* **`float`:** simples, mas com erros de arredondamento.
* **`Decimal` guardado como texto:** exato, mas dificulta somas e comparações no banco.

## Justificativa
Sommerville (2018), cap. 7 (Projeto e implementação): decisões de implementação devem favorecer a correção dos resultados. Com inteiros, a soma e a comparação são exatas, e as somas do resumo e do faturamento podem ser feitas direto em SQL.

## Consequências positivas
Cálculos exatos (por exemplo, R$ 210,00 menos R$ 201,50 dá exatamente R$ 8,50 de taxa); consultas de soma simples.

## Riscos e consequências negativas
Toda entrada e saída de valores precisa passar pelas funções de conversão. Valores zero, negativos ou inválidos são recusados na entrada.

## Como a decisão é verificada
`tests/test_calculos.py` (conversões e formatação) e `test_taxa_da_maquininha_e_a_diferenca_entre_o_total_e_o_que_caiu_na_conta`.
