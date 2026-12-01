from ajudantes import TOKEN, consultar, definir_csrf, entrar, lancar_saida, ultimo_contexto


def test_lancar_saida_guarda_o_valor_em_centavos(client, categoria_saida):
    entrar(client)
    resposta = lancar_saida(client, categoria_saida, "50,00")
    assert resposta.status_code == 302
    assert consultar("SELECT valor_centavos FROM saidas")[0][0] == 5000


def test_saida_com_valor_invalido_e_recusada(client, categoria_saida, contexto):
    entrar(client)
    lancar_saida(client, categoria_saida, "abc")
    assert ultimo_contexto(contexto, "saida_form.html")["erro"].startswith("Informe um valor válido")
    assert consultar("SELECT COUNT(*) FROM saidas")[0][0] == 0


def test_saida_com_categoria_invalida_e_recusada(client, contexto):
    entrar(client)
    lancar_saida(client, 9999, "50,00")
    assert ultimo_contexto(contexto, "saida_form.html")["erro"] == "Escolha uma categoria."


def test_apagar_saida(client, categoria_saida):
    entrar(client)
    lancar_saida(client, categoria_saida, "50,00")
    id_saida = consultar("SELECT id FROM saidas")[0][0]
    definir_csrf(client)
    client.post(f"/saidas/{id_saida}/apagar", data={"csrf": TOKEN})
    assert consultar("SELECT COUNT(*) FROM saidas")[0][0] == 0
