from lab.metricas import acuracia_por_campo, comparar


def test_comparar():
    esperado = {"uf": "ES", "valor_estimado": None}
    previsto = {"uf": "ES", "valor_estimado": 100.0, "orgao": "X"}
    assert comparar(esperado, previsto) == {"uf": True, "valor_estimado": False}


def test_campo_ausente_conta_como_erro():
    assert comparar({"uf": "ES"}, {}) == {"uf": False}


def test_acuracia():
    resultados = [{"uf": True, "numero": True}, {"uf": False, "numero": True}]
    assert acuracia_por_campo(resultados) == {"uf": 0.5, "numero": 1.0}
    assert acuracia_por_campo([]) == {}
