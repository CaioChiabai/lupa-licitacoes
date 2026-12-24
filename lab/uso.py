from dataclasses import dataclass

PRECO_ENTRADA = 0.30  # US$ por 1 milhão de tokens
PRECO_SAIDA = 2.50


class ErroLLM(Exception):
    """Base para qualquer falha ao usar o modelo."""


class RespostaInvalida(ErroLLM):
    """O modelo respondeu, mas a resposta não serve."""


@dataclass(frozen=True)
class Uso:
    entrada: int
    saida: int
    latencia_s: float

    def __post_init__(self) -> None:
        if self.entrada < 0 or self.saida < 0:
            raise ValueError("tokens não podem ser negativos")

    @property
    def custo_usd(self) -> float:
        return (self.entrada * PRECO_ENTRADA + self.saida * PRECO_SAIDA) / 1_000_000


def somar(usos: list[Uso]) -> Uso:
    return Uso(
        entrada=sum(u.entrada for u in usos),
        saida=sum(u.saida for u in usos),
        latencia_s=sum(u.latencia_s for u in usos),
    )