# Lupa Licitações

Extrai dados estruturados de avisos de licitação do Diário Oficial com um LLM e mede o acerto.

## Avaliação dos prompts

8 avisos (5 reais e 3 fictícios), com gabarito feito à mão.

| Prompt | numero | modalidade | uf | data_abertura | valor_estimado | custo total |
|---|---|---|---|---|---|---|
| v1 | 88% | 100% | 100% | 88% | 100% | US$ 0.00313 |
| v2 | 100% | 100% | 100% | 100% | 100% | US$ 0.00391 |

## Erros encontrados

- **Número com ponto:** o v1 devolveu `90.002/2024`, copiando o texto. O v2 ganhou uma regra de formato e passou a devolver `90002/2024`.
- **Data inventada pelo schema:** quando `data_abertura` não aceitava vazio, o modelo usou a data de publicação em um aviso suspenso. O campo passou a aceitar `null`.

## Limitações

Com 8 casos, um único erro muda a nota do campo em 12,5 pontos percentuais. As regras do v2 foram escritas depois de ver esses avisos, então falta testar com avisos novos.