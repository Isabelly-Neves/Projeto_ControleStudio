from ajudantes import SENHA, definir_csrf, entrar, ultimo_contexto


def test_pagina_protegida_redireciona_para_o_login(client):
    resposta = client.get("/")
    assert resposta.status_code == 302
    assert "/login" in resposta.headers["Location"]


def test_login_correto_abre_a_sessao(client):
    resposta = entrar(client)
    assert resposta.status_code == 302
    with client.session_transaction() as sessao:
        assert "usuario_id" in sessao
    assert client.get("/").status_code == 200


def test_senha_errada_nao_abre_a_sessao(client, contexto):
    resposta = entrar(client, senha="errada")
    assert resposta.status_code == 200
    with client.session_transaction() as sessao:
        assert "usuario_id" not in sessao
    assert ultimo_contexto(contexto, "login.html")["erro"] == "Usuário ou senha incorretos."


def test_usuario_inexistente_nao_entra(client, contexto):
    entrar(client, usuario="ninguem")
    assert ultimo_contexto(contexto, "login.html")["erro"] == "Usuário ou senha incorretos."


def test_bloqueia_a_conta_apos_cinco_tentativas_erradas(client, contexto):
    for _ in range(5):
        entrar(client, senha="errada")
    entrar(client, senha=SENHA)  # senha certa, mas a conta já está bloqueada
    assert ultimo_contexto(contexto, "login.html")["erro"].startswith("Muitas tentativas")
    with client.session_transaction() as sessao:
        assert "usuario_id" not in sessao


def test_post_sem_token_csrf_e_recusado(client):
    resposta = client.post("/login", data={"usuario": "teste", "senha": SENHA})
    assert resposta.status_code == 400


def test_cabecalhos_de_seguranca_estao_presentes(client):
    resposta = client.get("/login")
    assert resposta.headers["X-Content-Type-Options"] == "nosniff"
    assert resposta.headers["X-Frame-Options"] == "DENY"
    assert resposta.headers["Cache-Control"] == "no-store"


def test_logout_encerra_a_sessao(client):
    entrar(client)
    definir_csrf(client)
    resposta = client.post("/logout", data={"csrf": "token-csrf-de-teste"})
    assert resposta.status_code == 302
    assert client.get("/").status_code == 302
