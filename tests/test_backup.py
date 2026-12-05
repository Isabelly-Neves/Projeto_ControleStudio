import shutil
from pathlib import Path

import app as modulo_app
import backup_banco
from ajudantes import entrar, lancar_atendimento, ultimo_contexto


def test_backup_gera_arquivo_com_os_mesmos_dados(client, item, tmp_path):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")], recebido="96,50")
    banco = Path(modulo_app.DATABASE)
    copia = backup_banco.fazer_backup(banco, tmp_path / "backups")
    assert copia.exists()
    assert backup_banco.contar(copia) == backup_banco.contar(banco)
    assert backup_banco.contar(copia)["atendimentos"] == 1


def test_restauracao_devolve_os_dados_perdidos(client, item, tmp_path, contexto):
    entrar(client)
    lancar_atendimento(client, [(item, "100,00")], recebido="96,50")
    banco = Path(modulo_app.DATABASE)
    copia = backup_banco.fazer_backup(banco, tmp_path / "backups")
    antes = backup_banco.contar(banco)

    banco.unlink()  # simula a perda do banco
    assert not banco.exists()
    shutil.copy(copia, banco)  # restauração: copiar o backup de volta

    assert backup_banco.contar(banco) == antes
    assert client.get("/atendimentos").status_code == 200
    assert len(ultimo_contexto(contexto, "atendimentos.html")["atendimentos"]) == 1
