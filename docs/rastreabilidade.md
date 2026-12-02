# Matriz de rastreabilidade requisito → código → teste (Ficha 3)

Projeto: controle financeiro do studio Furo Delicado · Autora: Isabelly Neves

Preencha a coluna "Resultado" depois de rodar o pipeline, com o link da execução verde no GitHub Actions.

| ID | Requisito | Código (app.py) | Teste automatizado | Resultado |
|---|---|---|---|---|
| RF-01 | Só acessa o sistema quem fez login | `exigir_login`, `login` | `test_login.py::test_pagina_protegida_redireciona_para_o_login`, `test_login_correto_abre_a_sessao` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-02 | Senha errada ou usuário inexistente não entra | `login` | `test_senha_errada_nao_abre_a_sessao`, `test_usuario_inexistente_nao_entra` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-03 | A conta é bloqueada após 5 tentativas erradas | `login` (MAX_FALHAS) | `test_bloqueia_a_conta_apos_cinco_tentativas_erradas` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-04 | Todo POST exige token CSRF e as respostas levam cabeçalhos de segurança | `verificar_csrf`, `cabecalhos_de_seguranca` | `test_post_sem_token_csrf_e_recusado`, `test_cabecalhos_de_seguranca_estao_presentes` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-05 | Um atendimento pode ter vários itens e o total é a soma deles | `atendimento_form` | `test_atendimento_com_varios_itens_soma_os_valores` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-06 | A taxa da maquininha é a diferença entre o total e o valor que caiu na conta | `atendimento_form` (campo "recebido") | `test_taxa_da_maquininha_e_a_diferenca_entre_o_total_e_o_que_caiu_na_conta`, `test_valor_recebido_vazio_significa_sem_taxa`, `test_recebido_maior_que_o_total_e_recusado` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-07 | Entradas inválidas (item, valor, forma de pagamento) são recusadas sem gravar nada | `atendimento_form` | `test_atendimento_sem_itens_e_recusado`, `test_valor_de_item_invalido_e_recusado`, `test_forma_de_pagamento_invalida_e_recusada` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-08 | Atendimentos podem ser editados e apagados (os itens acompanham) | `atendimento_form`, `atendimento_apagar` | `test_editar_atendimento_troca_os_itens_antigos_pelos_novos`, `test_apagar_atendimento_apaga_tambem_os_itens` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-09 | Saídas podem ser lançadas, validadas e apagadas | `saida_form`, `saida_apagar` | `test_saidas.py` (4 testes) | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-10 | O resumo do mês mostra quanto entrou, quanto saiu e o lucro | `resumo` | `test_resumo_calcula_entrou_saiu_e_lucro`, `test_resumo_sem_lancamentos_fica_zerado`, `test_resumo_ignora_lancamentos_de_outros_meses` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-11 | O faturamento é agrupado por serviço e por categoria | `faturamento` | `test_faturamento_soma_por_servico_e_categoria`, `test_faturamento_sem_lancamentos_nao_quebra` | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |
| RF-12 | Valores digitados em reais são convertidos e exibidos corretamente | `reais_para_centavos`, `centavos_para_reais`, `brl`, `data_br` | `test_calculos.py` (5 testes) | [Passou (Actions #3)](https://github.com/Isabelly-Neves/Projeto_ControleStudio/actions/runs/46734630505) |

## Requisito sem teste ainda

- Cálculo automático da comissão da funcionária: **fora do escopo** desta entrega (hoje a comissão e o fixo são lançados à mão como saída). O campo `agendado_por` já existe em `atendimentos` e facilita a atualização futura.
- Acesso responsivo (celular e computador): verificado **manualmente**, com os prints de `docs/prints/` (emulação de iPhone 16 de 393 px e janela de computador). Ver `docs/prototipo_interface.md`, seção 3 (RNF-01).