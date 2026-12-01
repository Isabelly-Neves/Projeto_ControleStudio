from ajudantes import entrar, lancar_atendimento, lancar_saida, ultimo_contexto


def test_resumo_calcula_entrou_saiu_e_lucro(client, item, categoria_saida, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")], recebido="96,50")  # a taxa de R$ 3,50 não entra no caixa
    lancar_saida(client, categoria_saida, "20,00")
    assert client.get("/").status_code == 200
    resumo = ultimo_contexto(contexto, "resumo.html")
    assert (resumo["entrou"], resumo["saiu"], resumo["lucro"]) == (9650, 2000, 7650)


def test_resumo_sem_lancamentos_fica_zerado(client, contexto):
    entrar(client)
    client.get("/")
    resumo = ultimo_contexto(contexto, "resumo.html")
    assert (resumo["entrou"], resumo["saiu"], resumo["lucro"]) == (0, 0, 0)


def test_resumo_ignora_lancamentos_de_outros_meses(client, item, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")], data="2020-01-15")
    client.get("/")
    assert ultimo_contexto(contexto, "resumo.html")["entrou"] == 0


def test_faturamento_soma_por_servico_e_categoria(client, item, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")])
    lancar_atendimento(client, [(item, "60,00")])
    assert client.get("/faturamento").status_code == 200
    pagina = ultimo_contexto(contexto, "faturamento.html")
    assert pagina["total"] == 16000
    assert pagina["servicos"][0]["quantidade"] == 2
    assert pagina["servicos"][0]["pct"] == 100
    assert pagina["categorias"] == [("Categoria de teste", 16000)]


def test_faturamento_sem_lancamentos_nao_quebra(client, contexto):
    entrar(client)
    assert client.get("/faturamento").status_code == 200
    assert ultimo_contexto(contexto, "faturamento.html")["total"] == 0
