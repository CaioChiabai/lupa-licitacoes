import asyncio
from pathlib import Path
from time import perf_counter

from openai import AsyncOpenAI

from lab.cliente import ClienteLLM
from lab.config import CREDENCIAIS, MODELO
from lab.modelos import Aviso
from lab.uso import somar


async def main() -> None:
    api = AsyncOpenAI(**CREDENCIAIS, timeout=30, max_retries=3)
    cliente = ClienteLLM(api, MODELO)
    prompt = Path("prompts/extrator_v2.md").read_text(encoding="utf-8")
    textos = [a.read_text(encoding="utf-8") for a in sorted(Path("dados/avisos").glob("*.txt"))]

    inicio = perf_counter()
    pares = await asyncio.gather(*(cliente.extrair(t, prompt, Aviso) for t in textos))
    tempo_real = perf_counter() - inicio

    total = somar([uso for _, uso in pares])
    print(f"{len(pares)} avisos, US$ {total.custo_usd:.5f}")
    print(f"soma das latências: {total.latencia_s:.1f}s | tempo real: {tempo_real:.1f}s")


asyncio.run(main())