import asyncio
import json
from pathlib import Path
from time import perf_counter

from openai import AsyncOpenAI, OpenAIError
from pydantic import BaseModel, ValidationError

from lab.uso import ErroLLM, RespostaInvalida, Uso


class ClienteLLM:
    def __init__(
        self,
        api: AsyncOpenAI,
        modelo: str,
        simultaneas: int = 3,
        tentativas: int = 2,
        log: Path = Path("logs/chamadas.jsonl"),
    ) -> None:
        self.api = api
        self.modelo = modelo
        self.vagas = asyncio.Semaphore(simultaneas)
        self.tentativas = tentativas
        self.log = log

    async def extrair[T: BaseModel](
        self, texto: str, prompt: str, formato: type[T]
    ) -> tuple[T, Uso]:
        """Devolve o objeto validado. Se a resposta vier inválida, tenta de novo."""
        mensagens = [
            {"role": "system", "content": prompt},
            {"role": "user", "content": texto},
        ]
        for _ in range(self.tentativas):
            try:
                async with self.vagas:
                    inicio = perf_counter()
                    r = await self.api.chat.completions.parse(
                        model=self.modelo, messages=mensagens, response_format=formato
                    )
            except ValidationError:
                self._registrar("resposta_invalida", None)
                continue
            except OpenAIError as e:
                self._registrar(type(e).__name__, None)
                raise ErroLLM(f"falha na chamada: {type(e).__name__}") from e
            entrada = r.usage.prompt_tokens
            uso = Uso(entrada, r.usage.total_tokens - entrada, perf_counter() - inicio)
            objeto = r.choices[0].message.parsed
            self._registrar("ok" if objeto else "resposta_invalida", uso)
            if objeto:
                return objeto, uso
        raise RespostaInvalida(f"sem resposta válida em {self.tentativas} tentativas")

    def _registrar(self, status: str, uso: Uso | None) -> None:
        linha = {"modelo": self.modelo, "status": status}
        if uso:
            linha |= {
                "entrada": uso.entrada,
                "saida": uso.saida,
                "custo_usd": uso.custo_usd,
                "latencia_s": round(uso.latencia_s, 2),
            }
        self.log.parent.mkdir(parents=True, exist_ok=True)
        with self.log.open("a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")