# ADR-001: Flask como framework web

* **Status:** aceita
* **Data:** 28/10/2026 (registrada em 03/12/2026)

## Contexto e problema
O studio precisa de um sistema web simples, usado por uma única pessoa, que funcione no celular e no computador. O prazo é curto e a desenvolvedora é uma só.

## Decisão
Usar **Python com Flask**, renderizando as telas no servidor com templates Jinja2.

## Alternativas analisadas
* **Django:** traz administração e autenticação prontas, mas é mais pesado e tem mais convenções do que o sistema precisa.
* **Aplicação de página única (front-end separado da API):** exigiria duas bases de código e mais tempo.

## Justificativa
Sommerville (2018), cap. 6 (Projeto de arquitetura): uma arquitetura em camadas, com apresentação, regras e dados separados, é adequada a sistemas pequenos e fáceis de manter. Sommerville (2018), cap. 7 (Projeto e implementação): preferir ferramentas conhecidas que reduzam o esforço de implementação. O Flask dá controle explícito das rotas, da sessão e da segurança com poucas dependências.

## Consequências positivas
Entrega rápida; código pequeno e legível em um só módulo (`app.py`); fácil de testar com o cliente de testes do próprio Flask.

## Riscos e consequências negativas
Autenticação, proteção CSRF e bloqueio por tentativas precisam ser implementados à mão (ver ADR-004). Se o sistema crescer, o `app.py` deverá ser dividido em módulos.

## Como a decisão é verificada
Os testes em `tests/` exercitam todas as rotas pelo cliente de testes do Flask (cobertura de 92% do `app.py`).
