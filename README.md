# Controle financeiro do Furo Delicado

![Testes](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/workflows/tests.yml/badge.svg)

Sistema web para controlar as entradas, as saídas e o faturamento do studio de perfuração **Furo Delicado**. Substitui o caderno de anotações e passa a mostrar o que antes ficava invisível: o valor cobrado de cada serviço, a taxa da maquininha e o lucro do mês.

Projeto Integrador de Engenharia de Software (CEUB, Ciência da Computação, 2026/2), opção B (projeto pessoal). Autora: **Isabelly Neves**. Professor: Uender Amaral.

## O que o sistema faz

* Login com senha, com bloqueio por tentativas e proteção contra CSRF.
* Lançamento de **atendimentos** com vários itens (serviços e joias), forma de pagamento e quanto caiu na conta. A taxa da maquininha é a diferença entre o total e o valor recebido.
* Lançamento de **saídas** (despesas), com edição e exclusão.
* **Resumo do mês:** quanto entrou (líquido), quanto saiu e o lucro.
* **Faturamento** por serviço e por categoria, mês a mês (valor cobrado, antes da taxa).
* Interface responsiva para celular e computador.

Fora desta versão: hospedagem na internet, cálculo automático da comissão da funcionária e versão multiempresa (ver "Próximos passos").

## Tecnologias

Python, Flask, SQLite, HTML com Jinja2 e CSS. Testes com pytest e GitHub Actions.

## Como executar (Windows, PowerShell)

Requisito: Python 3.12 ou superior.

```powershell
git clone https://github.com/Isabelly-Neves/Projeto_ControleStudio.git
cd Projeto_ControleStudio
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python init_db.py
python criar_usuario.py
flask --app app run
```

Abra `http://127.0.0.1:5000` no navegador e entre com o usuário criado no passo `criar_usuario.py`.

* `init_db.py` cria o banco `studio.db` a partir do `schema.sql`.
* `criar_usuario.py` cria o usuário de acesso. A senha é guardada com hash e **nunca** vai para o repositório.

### Variáveis de ambiente

| Variável | Para que serve |
|---|---|
| `SECRET_KEY` | Chave que assina o cookie de sessão. Se não existir, o sistema cria o arquivo `secret_key.txt` (ignorado pelo Git). |
| `PRODUCAO` | Use `PRODUCAO=1` apenas quando o sistema estiver atrás de **HTTPS**. Ela ativa o cookie seguro e o cabeçalho HSTS; sem HTTPS o login não funciona. |

### Usar pelo celular na rede local (opcional)

Com o computador e o celular na mesma rede Wi-Fi de confiança:

```powershell
flask --app app run --host 0.0.0.0
```

No celular, abra `http://ENDERECO-DO-COMPUTADOR:5000`. Isso é apenas para testes: não há HTTPS nesse modo.

## Testes

```powershell
pip install -r requirements-dev.txt
pytest -v
pytest --cov=app --cov-report=term-missing
```

São 39 testes automatizados, com cobertura de 92% do `app.py`. Eles rodam sozinhos a cada push pelo GitHub Actions (`.github/workflows/tests.yml`) e usam um banco temporário, sem tocar no `studio.db` real. A matriz de rastreabilidade está em `docs/rastreabilidade.md`.

## Estrutura do repositório

```
app.py                   rotas, segurança e regras financeiras
schema.sql               tabelas do banco
init_db.py               cria o banco
criar_usuario.py         cria o usuário de acesso
templates/               telas (Jinja2)
tests/                   testes automatizados (pytest)
docs/                    documentação do projeto
.github/workflows/       pipeline de testes
```

## Documentação (`docs/`)

| Documento | Conteúdo |
|---|---|
| `processo_bpmn.md` | Processo atual (caderno) e processo com o sistema, em BPMN |
| `requisitos_backlog.md` | Requisitos e backlog priorizado (MoSCoW) |
| `arquitetura_uml.md` | Arquitetura, modelo de dados e diagramas UML |
| `prototipo_interface.md` | Telas, wireframes e prints do sistema |
| `rastreabilidade.md` | Requisito, código e teste (Ficha 3) |
| `adr/` | Decisões de arquitetura (ADR-001 a ADR-005) |
| `roteiro_retomada.md` | Como outra pessoa assume e mantém o sistema |
| `gestao/` | Plano de gerenciamento (Kit A01 a A12) e acompanhamento do Kanban |

## Gestão do projeto

O trabalho é acompanhado em um quadro Kanban no GitHub Projects ("Controle Studio · Kanban"), com cartões ligados às issues deste repositório. A abordagem é híbrida: marcos fixos da disciplina com entrega incremental. Detalhes em `docs/gestao/kanban.md`.

## Próximos passos

* Hospedar o sistema na internet, com HTTPS (ADR-005).
* Calcular automaticamente a comissão e o fixo semanal da funcionária, usando o campo `agendado_por`.
* Navegar entre meses no resumo e exportar o relatório do mês.
* Versão multiempresa (projeto Lumina).
