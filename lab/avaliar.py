import json
import sys
from pathlib import Path

from lab.extrair import extrair
from lab.metricas import acuracia_por_campo, comparar
from lab.uso import somar

versao = sys.argv[1]  # v1 ou v2
prompt = Path(f"prompts/extrator_{versao}.md").read_text(encoding="utf-8")
gabarito = json.loads(Path("dados/gabarito.json").read_text(encoding="utf-8"))

resultados, usos, extraidos = [], [], []
for caso, esperado in gabarito.items():
    texto = Path(f"dados/avisos/{caso}.txt").read_text(encoding="utf-8")
    aviso, uso = extrair(texto, prompt)
    previsto = aviso.model_dump(mode="json")
    acertos = comparar(esperado, previsto)
    for campo, ok in acertos.items():
        if not ok:
            print(f"{caso} {campo}: esperado {esperado[campo]!r}, veio {previsto[campo]!r}")
    resultados.append(acertos)
    usos.append(uso)
    extraidos.append(previsto)

print(f"\nPrompt {versao}, {len(resultados)} casos")
for campo, valor in acuracia_por_campo(resultados).items():
    print(f"  {campo:<16}{valor:.0%}")
total = somar(usos)
print(f"  custo US$ {total.custo_usd:.5f}, {total.latencia_s / len(usos):.1f}s por aviso")

saida = json.dumps(extraidos, ensure_ascii=False, indent=2)
Path("dados/extraidos.json").write_text(saida, encoding="utf-8")