import json
from collections.abc import Callable


def executar(funcoes: dict[str, Callable], nome: str, argumentos: str) -> str:
    """Roda a ferramenta pedida e devolve sempre um texto JSON, mesmo em caso de erro."""
    if nome not in funcoes:
        return json.dumps({"erro": f"ferramenta desconhecida: {nome}"}, ensure_ascii=False)
    try:
        resultado = funcoes[nome](**json.loads(argumentos))
    except (TypeError, ValueError) as e:
        return json.dumps({"erro": str(e)}, ensure_ascii=False)
    return json.dumps(resultado, ensure_ascii=False)