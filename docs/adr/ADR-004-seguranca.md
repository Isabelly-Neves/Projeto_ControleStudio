# ADR-004: controles de segurança do acesso

* **Status:** aceita
* **Data:** 28/10/2026 (registrada em 03/12/2026)

## Contexto e problema
O sistema guarda dados financeiros reais do studio. Qualquer pessoa com o endereço não deve conseguir ver ou alterar os lançamentos.

## Decisão
* Login com usuário e senha, com a senha guardada como **hash**.
* **Bloqueio** da conta por 15 minutos após 5 tentativas erradas.
* **Token CSRF** obrigatório em todo POST.
* Cookie de sessão `HttpOnly` e `SameSite=Lax`, e `Secure` quando `PRODUCAO=1`.
* Cabeçalhos de segurança nas respostas (`X-Content-Type-Options`, `X-Frame-Options`, `Cache-Control: no-store`, e HSTS em produção).
* A chave da sessão vem da variável `SECRET_KEY` ou do arquivo `secret_key.txt`, que nunca vai para o GitHub.

## Alternativas analisadas
* **Login sem bloqueio nem CSRF:** mais simples, mas deixa o sistema exposto a tentativas de adivinhar a senha e a requisições forjadas.
* **Biblioteca de autenticação pronta:** reduziria o código, mas traz dependências que o tamanho do sistema não justifica.

## Justificativa
Sommerville (2018), cap. 13 (Engenharia de segurança; conferir o número do capítulo no sumário da edição consultada): a segurança deve ser considerada desde o projeto, com controles em camadas. Aqui, o custo de cada controle é baixo comparado ao dano de um vazamento de dados reais.

## Consequências positivas
Superfície de ataque reduzida; comportamento coberto por testes automatizados.

## Riscos e consequências negativas
Sem HTTPS (execução local) o cookie não é `Secure`; por isso a hospedagem futura deve usar HTTPS e `PRODUCAO=1` (ADR-005). O bloqueio por tentativas é por conta, não por endereço de origem.

## Como a decisão é verificada
`tests/test_login.py`: página protegida, senha errada, usuário inexistente, bloqueio após 5 tentativas, POST sem token CSRF, cabeçalhos de segurança e logout.
