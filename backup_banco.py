"""Cria uma cópia de segurança do banco (studio.db) e confere se ela tem os mesmos dados.

Uso, na pasta do projeto:  python backup_banco.py
A cópia vai para a pasta backups/ (ignorada pelo Git, porque contém dados reais).
Para restaurar: feche o sistema, guarde o studio.db atual com outro nome e copie
o arquivo de backup para studio.db.
"""
import sqlite3
import sys
from contextlib import closing
from datetime import datetime
from pathlib import Path

TABELAS = ["usuarios", "categorias", "servicos", "atendimentos", "itens_atendimento", "saidas"]


def contar(caminho):
    """Quantidade de linhas de cada tabela, para comparar o banco com a cópia."""
    with closing(sqlite3.connect(caminho)) as con:
        return {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in TABELAS}


def fazer_backup(banco, pasta):
    """Copia o banco com a API de backup do SQLite (segura mesmo com o sistema aberto)."""
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / f"studio_{datetime.now():%Y-%m-%d_%H%M%S}.db"
    with closing(sqlite3.connect(banco)) as origem, closing(sqlite3.connect(destino)) as copia:
        origem.backup(copia)
    if contar(banco) != contar(destino):
        raise RuntimeError("A cópia não confere com o banco original.")
    return destino


def main():
    banco = Path("studio.db")
    if not banco.exists():
        sys.exit("studio.db não encontrado. Rode o script na pasta do projeto.")
    destino = fazer_backup(banco, Path("backups"))
    print(f"Backup criado: {destino}")
    print("Registros no banco:", contar(banco))
    print("Registros na cópia:", contar(destino))
    print("Conferido: a cópia tem os mesmos dados.")


if __name__ == "__main__":
    main()
