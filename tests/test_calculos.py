import pytest

from app import brl, centavos_para_reais, data_br, reais_para_centavos


@pytest.mark.parametrize("texto, esperado", [
    ("50,00", 5000),
    ("1.234,56", 123456),
    ("50.5", 5050),
    ("R$ 90,00", 9000),
    ("0,01", 1),
])
def test_reais_para_centavos_aceita_formatos_comuns(texto, esperado):
    assert reais_para_centavos(texto) == esperado


@pytest.mark.parametrize("texto", ["", "abc", "0", "-5,00", "NaN"])
def test_reais_para_centavos_rejeita_valores_invalidos(texto):
    with pytest.raises(ValueError):
        reais_para_centavos(texto)


def test_centavos_para_reais_formata_para_o_formulario():
    assert centavos_para_reais(12345) == "123,45"
    assert centavos_para_reais(5000) == "50,00"


def test_brl_formata_moeda_brasileira():
    assert brl(8000) == "R$ 80,00"
    assert brl(123456) == "R$ 1.234,56"
    assert brl(5) == "R$ 0,05"


def test_data_br_inverte_a_data_iso():
    assert data_br("2026-10-22") == "22/10/2026"
