# ADR-005: hospedagem na internet adiada para uma atualização futura

* **Status:** aceita
* **Data:** 03/12/2026

## Contexto e problema
A release v1.0.0 deve ser entregue até a defesa de 07/12/2026, e o prazo restante é curto. A hospedagem exigiria escolher o provedor, configurar HTTPS, variáveis de ambiente e rotina de backup no servidor, e ainda tratar o risco de expor dados reais.

## Decisão
Entregar a v1.0.0 **executável a partir do README**, em máquina local, com interface já responsiva. A hospedagem fica como atualização futura.

## Alternativas analisadas
* **Hospedar agora (provedor gratuito ou barato):** daria acesso de qualquer lugar, mas consumiria dias do prazo e traria risco com dados reais e HTTPS.
* **Hospedar com dados de demonstração:** reduz o risco, mas ainda consome tempo e não atende o uso real da dona do studio.

## Justificativa
Sommerville (2018), cap. 23, seção 23.4 (Planejamento ágil, p. 645 a 646): o prazo de entrega não é estendido; quando necessário, o escopo é reduzido. Esta decisão reduz o escopo para proteger a qualidade das demais entregas (testes, documentação e retomada).

## Consequências positivas
Menor risco de exposição de dados; mais tempo para testes, documentação e defesa.

## Riscos e consequências negativas
A dona do studio ainda não acessa o sistema de qualquer lugar. A demonstração depende da máquina local (risco R1 no A07, com vídeo de demonstração como reserva). Quando a hospedagem for feita, será preciso `PRODUCAO=1`, HTTPS e rotina de backup no servidor.

## Como a decisão é verificada
Cartão `fora do escopo` no quadro Kanban, requisito RNF-03 como W no backlog, e README descrevendo a execução local.
