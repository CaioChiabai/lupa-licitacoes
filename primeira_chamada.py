from lab.config import MODELO, api

# resposta = api.chat.completions.create(
#     model=MODELO,
#     messages=[
#         {"role": "system", "content": "Respond in English, in no more than two sentences."},
#         {"role": "user", "content": "What is an electronic auction?"},
#     ],
# )

# print(resposta.choices[0].message.content)
# print("motivo da parada:", resposta.choices[0].finish_reason)
# print("tokens de entrada:", resposta.usage.prompt_tokens)
# print("tokens de saída:", resposta.usage.total_tokens - resposta.usage.prompt_tokens)

historico = [
    {"role": "system", "content": "Responda em português, em no máximo duas frases."},
    {"role": "user", "content": "Meu nome é Caio."},
]

resposta = api.chat.completions.create(model=MODELO, messages=historico)

historico.append({"role": "assistant", "content": resposta.choices[0].message.content})
historico.append({"role": "user", "content": "Qual é o meu nome?"})

for mensagem in historico:
    print(mensagem["role"], "->", mensagem["content"])

resposta2 = api.chat.completions.create(model=MODELO, messages=historico)
print(resposta2.choices[0].message.content)
print("tokens de entrada:", resposta2.usage.prompt_tokens)