# Arquitetura do Sistema, Modelo de Dados e Diagramas UML

**Autora:** Isabelly Neves
**Referências:**
* SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018. Cap. 5 (Modelagem de sistema), Cap. 6 (Projeto de arquitetura) e Cap. 7 (Projeto e implementação).
* PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*, 9. ed., AMGH, 2021. Conceitos de projeto e arquitetura.

Os diagramas abaixo descrevem o sistema **como ele está implementado** (`app.py`, `schema.sql` e `templates/`).

---

## 1. Visão arquitetural (arquitetura em camadas)

O sistema segue uma **arquitetura em camadas** (Sommerville, Cap. 6). As camadas são lógicas: as rotas, a segurança e as regras financeiras ficam no mesmo módulo (`app.py`), separadas por seções, e a apresentação fica nos templates Jinja2.

```mermaid
flowchart LR
    subgraph Cliente ["Camada de apresentação"]
        Browser["Navegador no celular ou computador<br/>Templates Jinja2 + CSS responsivo"]
    end

    subgraph Servidor ["Camada de aplicação: Python e Flask (app.py)"]
        Routes["Rotas e controladores"]
        Security["Segurança: login, bloqueio por tentativas, CSRF, cabeçalhos"]
        Domain["Regras financeiras: conversão em centavos, validações, resumo e faturamento"]
    end

    subgraph Dados ["Camada de persistência"]
        SQLite[("SQLite: schema.sql e studio.db")]
    end

    Browser <-->|"HTTP/HTTPS e formulários POST"| Routes
    Routes <--> Security
    Routes <--> Domain
    Domain <-->|"SQL parametrizado"| SQLite
```

### Decisões arquiteturais
* **Python + Flask:** microframework leve, com controle explícito de rotas, sessão e segurança, adequado a um sistema pequeno com uma única usuária.
* **SQLite:** banco em arquivo único, fácil de copiar para backup e de reproduzir por terceiros sem servidor de banco de dados.
* **Valores em centavos (`INTEGER`):** todos os valores são guardados como inteiros e convertidos só na exibição, o que evita erros de arredondamento de `float`.
* **Segurança:** senha com hash, bloqueio por tentativas, token CSRF em todo POST, cookie de sessão `HttpOnly` e `SameSite=Lax`, e cabeçalhos de segurança nas respostas.

---

## 2. Diagrama de casos de uso

O Mermaid não tem um diagrama de casos de uso nativo, então ele é representado por um fluxograma com a notação de ator e casos de uso.

```mermaid
flowchart LR
    Dona(("Proprietária do studio"))

    subgraph Sistema ["Controle financeiro do Furo Delicado"]
        UC1(["UC01 Autenticar no sistema"])
        UC2(["UC02 Registrar atendimento com itens"])
        UC3(["UC03 Editar ou excluir atendimento"])
        UC4(["UC04 Registrar, editar ou excluir saída"])
        UC5(["UC05 Consultar resumo do mês"])
        UC6(["UC06 Consultar faturamento por serviço e categoria"])
    end

    Dona --> UC1
    Dona --> UC2
    Dona --> UC3
    Dona --> UC4
    Dona --> UC5
    Dona --> UC6

    UC2 -.->|"«include»"| UC1
    UC3 -.->|"«include»"| UC1
    UC4 -.->|"«include»"| UC1
    UC5 -.->|"«include»"| UC1
    UC6 -.->|"«include»"| UC1
```

| Caso de uso | Rota | Requisito |
|---|---|---|
| UC01 | `/login`, `/logout` | RF-01 a RF-04 |
| UC02 | `/atendimentos/novo` | RF-05 a RF-07 |
| UC03 | `/atendimentos/<id>/editar` e `/apagar` | RF-08 |
| UC04 | `/saidas/nova`, `/editar`, `/apagar` | RF-09 |
| UC05 | `/` | RF-10 |
| UC06 | `/faturamento` | RF-11 |

---

## 3. Modelo de dados (diagrama entidade-relacionamento)

```mermaid
erDiagram
    CATEGORIAS ||--o{ SERVICOS : possui
    CATEGORIAS ||--o{ ITENS_ATENDIMENTO : classifica
    SERVICOS ||--o{ ITENS_ATENDIMENTO : "descreve (opcional)"
    ATENDIMENTOS ||--|{ ITENS_ATENDIMENTO : contem
    CATEGORIAS ||--o{ SAIDAS : classifica

    USUARIOS {
        int id PK
        string nome UK
        string senha_hash
        int tentativas_falhas
        string bloqueado_ate
    }

    CATEGORIAS {
        int id PK
        string nome
        string tipo "entrada ou saida"
    }

    SERVICOS {
        int id PK
        string nome
        int categoria_id FK
    }

    ATENDIMENTOS {
        int id PK
        string data
        string cliente
        string forma_pagamento
        int recebido_centavos
        string agendado_por
        string descricao
    }

    ITENS_ATENDIMENTO {
        int id PK
        int atendimento_id FK
        int categoria_id FK
        int servico_id FK
        int valor_centavos
    }

    SAIDAS {
        int id PK
        string data
        int categoria_id FK
        int valor_centavos
        string descricao
    }
```

Pontos de leitura do modelo:
* O **total** de um atendimento não é guardado: é a soma de `valor_centavos` dos itens.
* O que **caiu na conta** é guardado em `recebido_centavos`. A **taxa da maquininha** não é guardada: ela é a diferença entre o total e `recebido_centavos`.
* `servico_id` é opcional: itens como "Venda de joia" têm só a categoria.
* Ao apagar um atendimento, os itens são apagados junto (`ON DELETE CASCADE`).
* A tabela `usuarios` é independente: o sistema atende a uma única proprietária e os lançamentos não guardam o autor.

---

## 4. Diagrama de classes (visão de domínio)

```mermaid
classDiagram
    class Categoria {
        +int id
        +string nome
        +string tipo
    }
    class Servico {
        +int id
        +string nome
    }
    class Atendimento {
        +int id
        +string data
        +string cliente
        +string forma_pagamento
        +int recebido_centavos
        +string agendado_por
        +string descricao
    }
    class ItemAtendimento {
        +int id
        +int valor_centavos
    }
    class Saida {
        +int id
        +string data
        +int valor_centavos
        +string descricao
    }
    class Usuario {
        +int id
        +string nome
        +string senha_hash
        +int tentativas_falhas
        +string bloqueado_ate
    }

    Categoria "1" --> "0..*" Servico : possui
    Atendimento "1" *-- "1..*" ItemAtendimento : contem
    ItemAtendimento "*" --> "1" Categoria : pertence a
    ItemAtendimento "*" --> "0..1" Servico : refere-se a
    Saida "*" --> "1" Categoria : pertence a
```

---

## 5. Diagrama de sequência: registrar atendimento (UC02)

```mermaid
sequenceDiagram
    actor U as Proprietária
    participant V as Formulário web
    participant C as Flask app.py
    participant DB as SQLite

    U->>V: Preenche itens, forma de pagamento e quanto caiu na conta
    V->>C: POST /atendimentos/novo com token CSRF
    C->>C: verificar_csrf e exigir_login
    C->>C: Valida itens e converte reais em centavos
    C->>C: Confere que recebido não é maior que o total
    alt Dados inválidos ou recebido maior que o total
        C-->>V: Exibe o formulário de novo com a mensagem de erro, sem gravar
    else Dados válidos
        C->>DB: INSERT em atendimentos e em itens_atendimento, na mesma transação
        DB-->>C: Commit
        C-->>V: Redireciona para a lista de atendimentos
    end
```

Se o token CSRF for inválido, a resposta é HTTP 400 antes de qualquer validação do formulário.

---

## 6. Decisões a registrar como ADR (`docs/adr/`)

| ADR | Decisão | Alternativa descartada |
|---|---|---|
| ADR-001 | Flask como framework | Django (mais pesado para o tamanho do sistema) |
| ADR-002 | SQLite como banco | PostgreSQL (exige servidor e manutenção) |
| ADR-003 | Valores monetários em centavos inteiros | `float` ou `Decimal` guardado como texto |
| ADR-004 | Segurança: hash de senha, bloqueio por tentativas, CSRF e cabeçalhos | Login sem bloqueio nem proteção de formulários |
