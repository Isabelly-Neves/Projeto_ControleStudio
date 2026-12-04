# ADR-002: SQLite como banco de dados

* **Status:** aceita
* **Data:** 22/10/2026 (registrada em 03/12/2026)

## Contexto e problema
O sistema guarda poucos dados, é usado por uma pessoa e precisa ser reproduzido por terceiros sem montar infraestrutura.

## Decisão
Usar **SQLite**, em um arquivo único (`studio.db`) criado pelo `init_db.py` a partir do `schema.sql`.

## Alternativas analisadas
* **PostgreSQL ou MySQL:** exigem servidor, usuário e manutenção, o que é desproporcional para o tamanho do sistema.
* **Planilha ou arquivos de texto:** sem integridade referencial e com risco de inconsistência.

## Justificativa
Sommerville (2018), cap. 6 (Projeto de arquitetura): a camada de dados deve ser escolhida pelas necessidades do sistema, e aqui as necessidades são volume baixo, um usuário e simplicidade de implantação. O SQLite mantém integridade relacional (chaves estrangeiras e exclusão em cascata dos itens do atendimento) e faz o backup ser uma cópia de arquivo.

## Consequências positivas
Nenhuma configuração de servidor; backup simples; testes usam um banco temporário.

## Riscos e consequências negativas
Não atende muitos usuários simultâneos nem a versão multiempresa (Lumina), que exigiria migrar para outro banco. O `studio.db` contém dados reais e **não** pode ir para o repositório (está no `.gitignore`). Sem backup, a perda do arquivo é a perda dos dados.

## Como a decisão é verificada
`schema.sql` versionado; testes de exclusão em cascata (`test_apagar_atendimento_apaga_tambem_os_itens`); procedimento de backup e restauração em `docs/roteiro_retomada.md`.
