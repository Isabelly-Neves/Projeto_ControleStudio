"""Funções de apoio usadas pelos testes (não são testes)."""
import sqlite3
from contextlib import closing
from datetime import date

import app as modulo_app

SENHA = "senha-de-teste"
TOKEN = "token-csrf-de-teste"


def consultar(sql, params=()):
    """Lê do banco temporário usado no teste."""
    with closing(sqlite3.connect(modulo_app.DATABASE)) as con:
        con.row_factory = sqlite3.Row
        return con.execute(sql, params).fetchall()


def executar(sql, params=()):
    """Escreve no banco temporário e devolve o id criado."""
    with closing(sqlite3.connect(modulo_app.DATABASE)) as con:
        cursor = con.execute(sql, params)
        con.commit()
        return cursor.lastrowid


def definir_csrf(client):
    """O sistema recusa todo POST sem o token da sessão; aqui colocamos um token conhecido."""
    with client.session_transaction() as sessao:
        sessao["csrf"] = TOKEN


def entrar(client, usuario="teste", senha=SENHA):
    definir_csrf(client)
    resposta = client.post("/login", data={"csrf": TOKEN, "usuario": usuario, "senha": senha})
    definir_csrf(client)  # o login limpa a sessão, então o token é recolocado
    return resposta


def lancar_atendimento(client, itens, recebido="", forma="pix", data=None, rota="/atendimentos/novo"):
    """itens: lista de pares (código do item, 'valor'), por exemplo [('s:1', '100,00')]."""
    definir_csrf(client)
    return client.post(rota, data={
        "csrf": TOKEN,
        "data": data or date.today().isoformat(),
        "cliente": "Cliente de teste",
        "forma_pagamento": forma,
        "recebido": recebido,
        "agendado_por": "",
        "descricao": "",
        "item": [codigo for codigo, _ in itens],
        "valor_item": [valor for _, valor in itens],
    })


def lancar_saida(client, categoria_id, valor, data=None):
    definir_csrf(client)
    return client.post("/saidas/nova", data={
        "csrf": TOKEN,
        "data": data or date.today().isoformat(),
        "categoria_id": str(categoria_id),
        "valor": valor,
        "descricao": "Saída de teste",
    })


def ultimo_contexto(registros, nome_do_template):
    """Devolve as variáveis que a última renderização do template recebeu."""
    for nome, contexto in reversed(registros):
        if nome == nome_do_template:
            return contexto
    raise AssertionError(f"o template {nome_do_template} não foi renderizado")
