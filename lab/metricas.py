def comparar(esperado: dict, previsto: dict) -> dict[str, bool]:
    """Diz, para cada campo do gabarito, se o modelo acertou."""
    acertos = {}
    for campo, valor in esperado.items():
        acertos[campo] = previsto.get(campo) == valor
    return acertos


def acuracia_por_campo(resultados: list[dict[str, bool]]) -> dict[str, float]:
    """Fração de acertos de cada campo. Lista vazia devolve {}."""
    if not resultados:
        return {}
    notas = {}
    for campo in resultados[0]:
        soma = sum(r[campo] for r in resultados)
        notas[campo] = soma / len(resultados)
    return notas