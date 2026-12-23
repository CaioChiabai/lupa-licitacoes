import math
import random

# Notas que o modelo daria para a próxima palavra de "O pregão foi..."
notas = {"adiado": 3.0, "aberto": 2.5, "suspenso": 1.5, "azul": -1.0}


def probabilidades(notas: dict[str, float], temperatura: float) -> dict[str, float]:
    pesos = {p: math.exp(n / temperatura) for p, n in notas.items()}
    total = sum(pesos.values())
    return {p: peso / total for p, peso in pesos.items()}


random.seed(42)
for t in (0.2, 1.0, 2.0):
    probs = probabilidades(notas, t)
    sorteio = random.choices(list(probs), weights=list(probs.values()), k=8)
    print(f"T={t}", {p: f"{v:.1%}" for p, v in probs.items()})
    print("     ", sorteio)