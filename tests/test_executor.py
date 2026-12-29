import json

from lab.executor import executar

FUNCOES = {"dobro": lambda n: n * 2, "idade": lambda texto: int(texto)}


def test_sucesso():
    assert executar(FUNCOES, "dobro", '{"n": 4}') == "8"


def test_ferramenta_inventada():
    assert "erro" in json.loads(executar(FUNCOES, "apagar_banco", "{}"))


def test_argumento_errado():
    assert "erro" in json.loads(executar(FUNCOES, "dobro", '{"x": 4}'))


def test_json_quebrado():
    assert "erro" in json.loads(executar(FUNCOES, "dobro", '{"n": '))


def test_valor_invalido():
    assert "erro" in json.loads(executar(FUNCOES, "idade", '{"texto": "abc"}'))
