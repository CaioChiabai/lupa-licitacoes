from time import perf_counter

from lab.config import MODELO, api

inicio = perf_counter()
primeiro = None
pedacos = api.chat.completions.create(
    model=MODELO,
    messages=[{"role": "user", "content": "Explique em 3 parágrafos o que é uma licitação."}],
    stream=True,
)
for pedaco in pedacos:
    if pedaco.choices and (texto := pedaco.choices[0].delta.content):
        primeiro = primeiro or perf_counter() - inicio
        print(texto, end="", flush=True)

print(f"\n\nprimeiro texto: {primeiro:.2f}s | total: {perf_counter() - inicio:.2f}s")