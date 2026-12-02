# Arquitetura do Sistema, Modelo de Dados e Diagramas UML

**Autora:** Isabelly Neves  
**Referências:**  
* SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018 — Cap. 5 (Modelagem de sistema), Cap. 6 (Projeto de arquitetura) e Cap. 7 (Projeto e implementação).  
* PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*, 9. ed., AMGH, 2021 — Conceitos de projeto e arquitetura.

---

## 1. Visão Arquitetural (Arquitetura em Camadas / MVC Simplificado)

O sistema foi estruturado seguindo o padrão **Arquitetura em Camadas** (Sommerville, Cap. 6), isolando interface, controle/regras de negócio e persistência:

```mermaid
flowchart LR
    subgraph Cliente [Camada de Apresentação]
        Browser[Navegador Mobile / Desktop<br/>HTML5 + CSS3 Responsivo + Jinja2]
    end

    subgraph Servidor [Camada de Aplicação - Python / Flask]
        Routes[Rotas e Controladores<br/>app.py]
        Security[Segurança e Sessão<br/>Login, Rate Limit, CSRF, Headers]
        Domain[Regras Financeiras<br/>Conversão Centavos, Taxas, Resumo]
    end

    subgraph Dados [Camada de Persistência]
        SQLite[(Banco Relacional SQLite<br/>schema.sql / studio.db)]
    end

    Browser <-->|HTTP / HTTPS + Form POST| Routes
    Routes <--> Security
    Routes <--> Domain
    Domain <-->|SQL Parametrizado| SQLite
```

### Decisões Arquiteturais Principais
* **Python + Flask:** Microframework leve que permite entrega rápida, controle explícito de rotas, sessão e segurança sem sobrecarga de dependências.
* **SQLite Relacional:** Banco em arquivo único, ideal para operação monousuária de pequeno porte, facilitando backup simples e reprodutibilidade por terceiros sem precisar configurar servidores externos de banco de dados.
* **Valores Monetários em Centavos (`INTEGER`):** Todos os valores financeiros são armazenados como inteiros (centavos) no SQLite e convertidos apenas na camada de exibição, eliminando erros de arredondamento de ponto flutuante (`float`).

---

## 2. Diagrama de Casos de Uso (UML)

```mermaid
flowchart LR
    Dona((Proprietária do Studio))

    subgraph Sistema [Sistema de Controle Financeiro - Furo Delicado]
        UC1([UC01 - Autenticar no Sistema])
        UC2([UC02 - Registrar Atendimento e Itens])
        UC3([UC03 - Editar / Excluir Atendimento])
        UC4([UC04 - Registrar / Excluir Saída])
        UC5([UC05 - Consultar Resumo Mensal])
        UC6([UC06 - Analisar Faturamento por Categoria])
    end

    Dona --> UC1
    Dona --> UC2
    Dona --> UC3
    Dona --> UC4
    Dona --> UC5
    Dona --> UC6

    UC2 -.->|<<include>>| UC1
    UC3 -.->|<<include>>| UC1
    UC4 -.->|<<include>>| UC1
    UC5 -.->|<<include>>| UC1
    UC6 -.->|<<include>>| UC1
```

---

## 3. Modelo de Dados Relacional / Diagrama de Entidades (UML)

```mermaid
erDiagram
    USUARIOS ||--o{ ATENDIMENTOS : registra
    ATENDIMENTOS ||--|{ ATENDIMENTO_ITENS : contem
    USUARIOS ||--o{ SAIDAS : lanca

    USUARIOS {
        int id PK
        string username UK
        string password_hash
        int tentativas_falhas
        datetime bloqueado_ate
    }

    ATENDIMENTOS {
        int id PK
        date data
        string cliente
        string agendado_por
        string forma_pagamento
        int valor_total_centavos
        int valor_recebido_centavos
        int taxa_centavos
        string observacao
    }

    ATENDIMENTO_ITENS {
        int id PK
        int atendimento_id FK
        string categoria
        string servico_ou_produto
        int quantidade
        int valor_unitario_centavos
    }

    SAIDAS {
        int id PK
        date data
        string categoria
        string descricao
        int valor_centavos
    }
```

---

## 4. Diagrama de Sequência — Registro de Atendimento com Taxa (UC02)

```mermaid
sequenceDiagram
    actor U as Proprietária
    participant V as Formulário Web (HTML)
    participant C as Flask (app.py)
    participant DB as SQLite

    U->>V: Preenche itens, pagamento e valor recebido
    V->>C: POST /atendimentos/novo (com csrf_token)
    C->>C: verificar_csrf()
    C->>C: Valida itens e converte reais_para_centavos()
    C->>C: Calcula taxa = total - recebido
    alt Dados Inválidos ou recebido > total
        C-->>V: Retorna erro de validação (HTTP 400 / Flash)
    else Dados Válidos
        C->>DB: INSERT INTO atendimentos (...)
        C->>DB: INSERT INTO atendimento_itens (...)
        DB-->>C: Commit realizado
        C-->>V: Redireciona para Resumo / Listagem (HTTP 302)
    end
```
