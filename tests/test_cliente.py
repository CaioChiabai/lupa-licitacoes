import asyncio
import json
from types import SimpleNamespace

import pytest
from openai import OpenAIError
from pydantic import BaseModel, ValidationError

from lab.cliente import ClienteLLM
from lab.uso import ErroLLM, RespostaInvalida


class Item(BaseModel):
    nome: str


def resposta(objeto):
    return SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(parsed=objeto))],
        usage=SimpleNamespace(prompt_tokens=100, total_tokens=120),
    )


def erro_de_validacao():
    try:
        Item.model_validate({})
    except ValidationError as e:
        return e


def criar(tmp_path, *saidas):
    """Cliente com uma API falsa, que devolve ou lança cada item de saidas, em ordem."""
    fila = list(saidas)

    async def parse(**_):
        saida = fila.pop(0)
        if isinstance(saida, Exception):
            raise saida
        return saida

    api = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(parse=parse)))
    return ClienteLLM(api, "falso", log=tmp_path / "log.jsonl")


def test_devolve_objeto_e_registra_uso(tmp_path):
    cliente = criar(tmp_path, resposta(Item(nome="a")))
    item, uso = asyncio.run(cliente.extrair("texto", "prompt", Item))
    assert item.nome == "a"
    assert (uso.entrada, uso.saida) == (100, 20)
    assert json.loads((tmp_path / "log.jsonl").read_text())["status"] == "ok"


def test_tenta_de_novo_quando_vem_invalido(tmp_path):
    cliente = criar(tmp_path, erro_de_validacao(), resposta(Item(nome="b")))
    item, _ = asyncio.run(cliente.extrair("texto", "prompt", Item))
    assert item.nome == "b"


def test_desiste_depois_do_limite(tmp_path):
    cliente = criar(tmp_path, resposta(None), resposta(None))
    with pytest.raises(RespostaInvalida):
        asyncio.run(cliente.extrair("texto", "prompt", Item))


def test_falha_da_api_vira_erro_do_projeto(tmp_path):
    cliente = criar(tmp_path, OpenAIError("fora do ar"))
    with pytest.raises(ErroLLM):
        asyncio.run(cliente.extrair("texto", "prompt", Item))
