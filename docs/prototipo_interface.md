# Protótipo de Interface e Fluxo de Telas

**Autora:** Isabelly Neves
**Referência:** SOMMERVILLE, Ian. *Engenharia de software*, 10. ed., Pearson, 2018. Cap. 4 e Cap. 7 (prototipação de interface).

Os wireframes abaixo foram atualizados para refletir as telas **como estão implementadas**. Os prints de cada tela estão na seção 3.

---

## 1. Diretrizes de design e usabilidade

A proprietária usa o sistema principalmente pelo **celular**, logo após cada atendimento. Por isso a interface segue estas diretrizes:
* **Mobile-first:** layout em uma coluna, campos largos e botões com boa área de toque, sem rolagem horizontal em telas estreitas.
* **Visual escuro e simples:** fundo grafite, texto claro e botão principal em azul, com o mesmo menu em todas as telas.
* **Prevenção de erros:** a data já vem preenchida com o dia de hoje, o campo "Quanto caiu na conta" explica que pode ficar vazio, e os erros aparecem em mensagens claras no próprio formulário.
* **Consistência:** o menu (Resumo, Atendimentos, Saídas, Faturamento, Sair) é o mesmo em todas as telas, e todo formulário tem os botões "Salvar" e "Cancelar".

---

## 2. Wireframes das telas principais

### Tela 1: Entrar (`/login`)
```text
+-----------------------------------+
| Entrar                            |
|                                   |
| Usuário                           |
| [ ___________________________ ]   |
|                                   |
| Senha                             |
| [ ___________________________ ]   |
|                                   |
| [ Entrar ]                        |
+-----------------------------------+
```

### Tela 2: Resumo (`/`)
```text
+-----------------------------------+
| Resumo  Atendimentos  Saídas      |
| Faturamento                  Sair |
+-----------------------------------+
| Resumo de 2026-12                 |
|                                   |
| Entrou                  R$ 301,50 |
| Saiu                     R$ 50,00 |
| Lucro                   R$ 251,50 |
+-----------------------------------+
```

### Tela 3: Lançar atendimento (`/atendimentos/novo`)
```text
+-----------------------------------+
| Lançar atendimento                |
|                                   |
| Data                              |
| [ 01/12/2026               ]      |
| Cliente (opcional)                |
| [ ___________________________ ]   |
|                                   |
| Serviço              Valor (R$)   |
| [ Perfuração: Hélix v ] [210] [x] |
| [ Adicionar item ]                |
|                                   |
| Forma de pagamento                |
| [ Cartão de crédito         v ]   |
| Quanto caiu na conta (R$)         |
| [ Deixe vazio se igual ao total ] |
| Agendado por (opcional)           |
| [ ___________________________ ]   |
| Observação (opcional)             |
| [ ___________________________ ]   |
|                                   |
| [ Salvar atendimento ] [Cancelar] |
+-----------------------------------+
```

### Tela 4: Lançar saída (`/saidas/nova`)
```text
+-----------------------------------+
| Lançar saída                      |
| Data        [ 01/12/2026      ]   |
| Categoria   [ Material descartável v ]
| Valor (R$)  [ 50 ]                |
| Descrição (opcional) [ ______ ]   |
| [ Salvar saída ] [ Cancelar ]     |
+-----------------------------------+
```

### Tela 5: Faturamento por serviço (`/faturamento`)
```text
+-----------------------------------+
| Faturamento por serviço           |
| <-      Dezembro de 2026          |
| Total faturado          R$ 310,00 |
|                                   |
| Por categoria                     |
| Perfuração              R$ 310,00 |
|                                   |
| Por serviço                       |
| Hélix                   R$ 210,00 |
| 1 vez · 68% do total              |
| [=============----------]          |
| Lóbulo                  R$ 100,00 |
| 1 vez · 32% do total              |
| [======-----------------]         |
+-----------------------------------+
```

---

## 3. Evidências do sistema funcionando (prints)

Os prints foram feitos com o sistema rodando. Os de celular usam a **emulação de iPhone 16 (393 × 852) do Chrome DevTools**, e os de computador usam a janela do navegador.

| Tela | Computador | Celular |
|---|---|---|
| Entrar | `docs/prints/login_desktop.png` | `docs/prints/login_mobile.png` |
| Resumo | `docs/prints/resumo_desktop.png` | `docs/prints/resumo_mobile.png` |
| Lançar atendimento | `docs/prints/atendimento_form_desktop.png` | `docs/prints/atendimento_form_mobile.png` |
| Opções de serviço | `docs/prints/atendimento_opcoes_servicos_desktop.png` | |
| Lançar saída | | `docs/prints/saida_form_mobile.png` |
| Faturamento | | `docs/prints/faturamento_mobile.png` |

### Coerência dos números entre as telas
* O atendimento do print de celular tem um serviço de R$ 210,00 pago no crédito, com R$ 201,50 na conta (taxa de R$ 8,50), e outro de R$ 100,00 sem taxa.
* O **faturamento** soma o valor cobrado: R$ 210,00 + R$ 100,00 = **R$ 310,00**.
* O **resumo** soma o que caiu na conta: R$ 201,50 + R$ 100,00 = **R$ 301,50**. Descontada a saída de R$ 50,00, o lucro é de **R$ 251,50**.
* A diferença entre faturamento e entrada (R$ 8,50) é exatamente a taxa da maquininha (RF-06, RF-10 e RF-11).

### Limites desta validação
* Os prints de celular são de emulação no navegador. Se possível, acrescente um print tirado no celular real.
