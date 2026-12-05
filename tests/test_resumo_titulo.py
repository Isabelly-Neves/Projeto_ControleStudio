from datetime import date

from app import MESES
from ajudantes import entrar, ultimo_contexto


def test_resumo_mostra_o_mes_por_extenso(client, contexto):
    entrar(client)
    client.get("/")
    hoje = date.today()
    esperado = f"{MESES[hoje.month - 1].capitalize()} de {hoje.year}"
    assert ultimo_contexto(contexto, "resumo.html")["titulo_mes"] == esperado
