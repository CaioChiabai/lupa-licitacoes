import sys

from lab.config import MODELO, api
from lab.executor import executar
from lab.ferramentas import ESQUEMAS, FUNCOES

MAX_PASSOS = 5
SISTEMA = (
    "Você responde perguntas sobre avisos de licitação usando as ferramentas. "
    "Não responda de cabeça. Se as ferramentas não trouxerem o dado, diga que não encontrou."
)


def perguntar(pergunta: str) -> str:
    mensagens = [
        {"role": "system", "content": SISTEMA},
        {"role": "user", "content": pergunta},
    ]
    for _ in range(MAX_PASSOS):
        resposta = api.chat.completions.create(model=MODELO, messages=mensagens, tools=ESQUEMAS)
        mensagem = resposta.choices[0].message
        if not mensagem.tool_calls:
            return mensagem.content or ""
        # Devolva a mensagem inteira: o Gemini exige os campos extras que vêm nela
        mensagens.append(mensagem.model_dump(exclude_none=True))
        for chamada in mensagem.tool_calls:
            nome, argumentos = chamada.function.name, chamada.function.arguments
            resultado = executar(FUNCOES, nome, argumentos)
            print(f"[ferramenta] {nome}({argumentos}) -> {resultado[:80]}")
            mensagens.append({"role": "tool", "tool_call_id": chamada.id, "content": resultado})
    return "Parei: limite de passos atingido."


if __name__ == "__main__":
    print(perguntar(sys.argv[1]))