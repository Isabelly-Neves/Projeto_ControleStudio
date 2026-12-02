# Protótipo de Interface e Fluxo de Telas

**Autora:** Isabelly Neves  
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018 — Cap. 4 e Cap. 7 (Prototipação de interface e validação com o usuário).

---

## 1. Diretrizes de Design e Usabilidade (Mobile-First)

Como a proprietária do studio utiliza o sistema principalmente pelo **celular** logo após concluir cada atendimento, a interface foi projetada com foco em:
* **Mobile-First e Responsividade:** Uso de layout flexível, botões com área de toque ampla e eliminação de rolagem horizontal em telas estreitas (375px).
* **Identidade Visual:** Paleta acolhedora alinhada à marca *Furo Delicado* (tons terrosos, dourado suave, bege e contraste legível).
* **Prevenção de Erros (Heurística de Nielsen):** Máscaras/placeholders claros para moeda (`0,00`), campos obrigatórios sinalizados e confirmação antes de excluir registros.

---

## 2. Wireframes das Telas Principais

### Tela 1 — Autenticação (`/login`)
```text
+-----------------------------------+
|         FURO DELICADO             |
|     Controle Financeiro           |
|                                   |
|  Usuário:                         |
|  [ ___________________________ ]  |
|                                   |
|  Senha:                           |
|  [ ___________________________ ]  |
|                                   |
|        [   ENTRAR   ]             |
+-----------------------------------+
```

### Tela 2 — Resumo Mensal / Dashboard (`/`)
```text
+-----------------------------------+
| Furo Delicado      [Mês: 11/2026] |
+-----------------------------------+
|  ENTRADAS       |  SAÍDAS         |
|  R$ 4.850,00    |  R$ 1.320,00    |
+-----------------------------------+
|  LUCRO LÍQUIDO: R$ 3.530,00       |
+-----------------------------------+
| [+ Novo Atendimento] [+ Saída]    |
+-----------------------------------+
| Faturamento por Categoria:        |
| • Perfuração:        R$ 2.900,00  |
| • Joias Titânio:     R$ 1.550,00  |
| • Pós-procedimento:    R$ 400,00  |
+-----------------------------------+
```

### Tela 3 — Novo Atendimento (`/atendimentos/novo`)
```text
+-----------------------------------+
| < Voltar      Novo Atendimento    |
+-----------------------------------+
| Data: [ 01/12/2026 ]              |
| Cliente: [ Ana Paula          ]   |
|                                   |
| --- Itens do Atendimento ---      |
| 1. [Perfuração Helix ] [R$ 120,00]|
| 2. [Joia Argola Ouro ] [R$ 180,00]|
| [+ Adicionar outro item]          |
|                                   |
| Total Calculado: R$ 300,00        |
| Pagamento: [ Crédito 1x v ]       |
| Valor Líquido Recebido:           |
| [ 288,50 ] (Taxa auto: R$ 11,50)  |
|                                   |
|     [ SALVAR ATENDIMENTO ]        |
+-----------------------------------+
```

---

## 3. Evidências de Implementação Real (Prints)

> **Checklist de evidência:** Salve os prints da aplicação rodando na pasta `docs/prints/` e referencie abaixo para comprovar a coerência entre protótipo, sistema funcionando e responsividade:
* `docs/prints/tela_login.png` — Tela de login
* `docs/prints/resumo_desktop.png` — Dashboard financeiro no computador
* `docs/prints/resumo_mobile.png` — Dashboard financeiro na visualização mobile (F12 / celular)
* `docs/prints/novo_atendimento_mobile.png` — Formulário de múltiplos itens no celular
