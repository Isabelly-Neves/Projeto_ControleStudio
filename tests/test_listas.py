from ajudantes import consultar, entrar, lancar_atendimento, lancar_saida, ultimo_contexto


def test_listas_exigem_login(client):
    for rota in ("/atendimentos", "/saidas"):
        resposta = client.get(rota)
        assert resposta.status_code == 302
        assert "/login" in resposta.headers["Location"]


def test_lista_de_atendimentos_vazia_nao_quebra(client, contexto):
    entrar(client)
    assert client.get("/atendimentos").status_code == 200
    assert list(ultimo_contexto(contexto, "atendimentos.html")["atendimentos"]) == []


def test_lista_de_atendimentos_mostra_total_recebido_e_itens(client, item, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00"), (item, "50,00")], recebido="140,00")
    assert client.get("/atendimentos").status_code == 200
    atendimentos = ultimo_contexto(contexto, "atendimentos.html")["atendimentos"]
    assert len(atendimentos) == 1
    assert (atendimentos[0]["total"], atendimentos[0]["recebido_centavos"]) == (15000, 14000)
    assert atendimentos[0]["itens"].count("Serviço de teste") == 2


def test_lista_de_atendimentos_mostra_o_mais_recente_primeiro(client, item, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "10,00")], data="2026-01-10")
    lancar_atendimento(client, [(item, "20,00")], data="2026-02-10")
    client.get("/atendimentos")
    datas = [a["data"] for a in ultimo_contexto(contexto, "atendimentos.html")["atendimentos"]]
    assert datas == ["2026-02-10", "2026-01-10"]


def test_lista_de_saidas_vazia_nao_quebra(client, contexto):
    entrar(client)
    assert client.get("/saidas").status_code == 200
    assert list(ultimo_contexto(contexto, "saidas.html")["saidas"]) == []


def test_lista_de_saidas_mostra_categoria_e_valor(client, categoria_saida, contexto):
    entrar(client)
    lancar_saida(client, categoria_saida, "50,00")
    assert client.get("/saidas").status_code == 200
    saidas = ultimo_contexto(contexto, "saidas.html")["saidas"]
    assert len(saidas) == 1
    assert (saidas[0]["categoria"], saidas[0]["valor_centavos"]) == ("Saída de teste", 5000)
