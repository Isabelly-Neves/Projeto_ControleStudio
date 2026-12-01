from ajudantes import TOKEN, consultar, definir_csrf, entrar, lancar_atendimento, ultimo_contexto


def total_e_recebido():
    total = consultar("SELECT SUM(valor_centavos) FROM itens_atendimento")[0][0]
    recebido = consultar("SELECT recebido_centavos FROM atendimentos")[0][0]
    return total, recebido


def quantos_atendimentos():
    return consultar("SELECT COUNT(*) FROM atendimentos")[0][0]


def test_taxa_da_maquininha_e_a_diferenca_entre_o_total_e_o_que_caiu_na_conta(client, item):
    entrar(client)
    resposta = lancar_atendimento(client, [(item, "100,00")], recebido="96,50", forma="credito")
    assert resposta.status_code == 302
    total, recebido = total_e_recebido()
    assert (total, recebido, total - recebido) == (10000, 9650, 350)


def test_valor_recebido_vazio_significa_sem_taxa(client, item):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")], recebido="")
    total, recebido = total_e_recebido()
    assert total == recebido == 10000


def test_atendimento_com_varios_itens_soma_os_valores(client, item):
    entrar(client)
    lancar_atendimento(client, [(item, "90,00"), (item, "60,00")])
    total, recebido = total_e_recebido()
    assert (total, recebido) == (15000, 15000)
    assert consultar("SELECT COUNT(*) FROM itens_atendimento")[0][0] == 2


def test_recebido_maior_que_o_total_e_recusado(client, item, contexto):
    entrar(client)
    resposta = lancar_atendimento(client, [(item, "100,00")], recebido="120,00")
    assert resposta.status_code == 200
    assert ultimo_contexto(contexto, "atendimento_form.html")["erro"].startswith(
        "O valor que caiu na conta não pode ser maior"
    )
    assert quantos_atendimentos() == 0


def test_atendimento_sem_itens_e_recusado(client, contexto):
    entrar(client)
    lancar_atendimento(client, [])
    assert ultimo_contexto(contexto, "atendimento_form.html")["erro"] == "Adicione pelo menos um item."
    assert quantos_atendimentos() == 0


def test_valor_de_item_invalido_e_recusado(client, item, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "abc")])
    assert ultimo_contexto(contexto, "atendimento_form.html")["erro"].startswith("Cada item precisa")
    assert quantos_atendimentos() == 0


def test_forma_de_pagamento_invalida_e_recusada(client, item, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")], forma="cheque")
    assert ultimo_contexto(contexto, "atendimento_form.html")["erro"] == "Escolha a forma de pagamento."
    assert quantos_atendimentos() == 0


def test_editar_atendimento_troca_os_itens_antigos_pelos_novos(client, item):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")])
    id_atendimento = consultar("SELECT id FROM atendimentos")[0][0]
    lancar_atendimento(client, [(item, "80,00")], rota=f"/atendimentos/{id_atendimento}/editar")
    total, recebido = total_e_recebido()
    assert (total, recebido) == (8000, 8000)
    assert consultar("SELECT COUNT(*) FROM itens_atendimento")[0][0] == 1


def test_apagar_atendimento_apaga_tambem_os_itens(client, item):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00"), (item, "50,00")])
    id_atendimento = consultar("SELECT id FROM atendimentos")[0][0]
    definir_csrf(client)
    resposta = client.post(f"/atendimentos/{id_atendimento}/apagar", data={"csrf": TOKEN})
    assert resposta.status_code == 302
    assert quantos_atendimentos() == 0
    assert consultar("SELECT COUNT(*) FROM itens_atendimento")[0][0] == 0
