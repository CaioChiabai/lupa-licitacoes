from datetime import date
from typing import Literal

from pydantic import BaseModel, Field

Modalidade = Literal["pregão", "concorrência", "leilão", "concurso", "diálogo competitivo"]


class Aviso(BaseModel):
    orgao: str
    numero: str = Field(description="Número e ano, como 90004/2026")
    modalidade: Modalidade
    objeto: str = Field(description="O que será contratado, em uma frase")
    uf: str | None = Field(description="Sigla do estado, com duas letras")
    data_abertura: date | None = Field(description="Data de abertura das propostas")
    valor_estimado: float | None = Field(description="Valor total em reais")