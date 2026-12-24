import pytest

from lab.uso import ErroLLM, RespostaInvalida, Uso, somar


def test_custo():
    assert Uso(1_000_000, 0, 1.0).custo_usd == pytest.approx(0.30)
    assert Uso(1000, 200, 1.0).custo_usd == pytest.approx(0.0008)


def test_somar():
    assert somar([Uso(10, 5, 1.0), Uso(20, 5, 0.5)]) == Uso(30, 10, 1.5)
    assert somar([]) == Uso(0, 0, 0)


def test_tokens_negativos():
    with pytest.raises(ValueError):
        Uso(-1, 0, 0.0)


def test_hierarquia_de_erros():
    assert issubclass(RespostaInvalida, ErroLLM)