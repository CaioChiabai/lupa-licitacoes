from pathlib import Path
from time import perf_counter

from lab.config import MODELO, api
from lab.modelos import Aviso
from lab.uso import RespostaInvalida, Uso


def extrair(texto: str, prompt: str) -> tuple[Aviso, Uso]:
    inicio = perf_counter()
    resposta = api.chat.completions.parse(
        model=MODELO,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": texto},
        ],
        response_format=Aviso,
    )
    aviso = resposta.choices[0].message.parsed
    if aviso is None:
        raise RespostaInvalida("o modelo não devolveu um aviso")
    entrada = resposta.usage.prompt_tokens
    saida = resposta.usage.total_tokens - entrada
    return aviso, Uso(entrada, saida, perf_counter() - inicio)


if __name__ == "__main__":
    prompt = Path("prompts/extrator_v1.md").read_text(encoding="utf-8")
    for arquivo in sorted(Path("dados/avisos").glob("*.txt")):
        texto = arquivo.read_text(encoding="utf-8")
        aviso, uso = extrair(texto, prompt)
        print(f"\n== {arquivo.stem} | US$ {uso.custo_usd:.6f} | {uso.latencia_s:.1f}s")
        print(aviso.model_dump_json(indent=2))
        if aviso.numero not in texto:
            print("ATENÇÃO: este número não aparece no texto original")