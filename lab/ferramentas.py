import json
from datetime import date
from pathlib import Path


def buscar_avisos(uf: str | None = None, modalidade: str | None = None) -> list[dict]:
    avisos = json.loads(Path("dados/extraidos.json").read_text(encoding="utf-8"))
    return [
        a
        for a in avisos
        if (uf is None or a["uf"] == uf) and (modalidade is None or a["modalidade"] == modalidade)
    ]


def dias_ate(data: str) -> int:
    return (date.fromisoformat(data) - date.today()).days


FUNCOES = {"buscar_avisos": buscar_avisos, "dias_ate": dias_ate}

ESQUEMAS = [
    {
        "type": "function",
        "function": {
            "name": "buscar_avisos",
            "description": "Lista os avisos de licitação salvos. Sem filtros, devolve todos.",
            "parameters": {
                "type": "object",
                "properties": {
                    "uf": {"type": "string", "description": "Sigla do estado, como ES"},
                    "modalidade": {"type": "string", "enum": ["pregão", "concorrência", "leilão"]},
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "dias_ate",
            "description": "Quantos dias faltam de hoje até uma data.",
            "parameters": {
                "type": "object",
                "properties": {"data": {"type": "string", "description": "Formato AAAA-MM-DD"}},
                "required": ["data"],
            },
        },
    },
]