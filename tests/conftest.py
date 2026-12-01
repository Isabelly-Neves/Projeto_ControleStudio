import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

import pytest
from flask import template_rendered
from werkzeug.security import generate_password_hash

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
os.environ.setdefault("SECRET_KEY", "chave-somente-para-testes")  # evita criar secret_key.txt

import app as modulo_app  # noqa: E402
from ajudantes import SENHA, executar  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Cliente do Flask com um banco novo e vazio (nunca toca no studio.db real)."""
    banco = tmp_path / "teste.db"
    monkeypatch.setattr(modulo_app, "DATABASE", str(banco))
    with closing(sqlite3.connect(banco)) as con:
        con.executescript((RAIZ / "schema.sql").read_text(encoding="utf-8"))
        con.execute(
            "INSERT INTO usuarios (nome, senha_hash) VALUES (?, ?)",
            ("teste", generate_password_hash(SENHA)),
        )
        con.commit()
    modulo_app.app.config.update(TESTING=True)
    with modulo_app.app.test_client() as c:
        yield c


@pytest.fixture
def item(client):
    """Um serviço cobrável de teste; devolve o código usado no formulário (ex.: 's:1')."""
    categoria = executar("INSERT INTO categorias (nome, tipo) VALUES ('Categoria de teste', 'entrada')")
    servico = executar("INSERT INTO servicos (nome, categoria_id) VALUES ('Serviço de teste', ?)", (categoria,))
    return f"s:{servico}"


@pytest.fixture
def categoria_saida(client):
    return executar("INSERT INTO categorias (nome, tipo) VALUES ('Saída de teste', 'saida')")


@pytest.fixture
def contexto():
    """Guarda as variáveis enviadas a cada template, para conferir os valores calculados."""
    registros = []

    def gravar(sender, template, context, **extra):
        registros.append((template.name, dict(context)))

    template_rendered.connect(gravar, modulo_app.app)
    yield registros
    template_rendered.disconnect(gravar, modulo_app.app)
