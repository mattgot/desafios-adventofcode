from collections import Counter
from pathlib import Path


def calcular_distancia_maxima(programa: str) -> int:
    indice_para_cor = ["r", "o", "y", "g", "b", "v"]
    
    letras = "".join(programa.split())
    estoque = Counter(letras)
    total_instrucoes = len(letras)

    posicao_atual = 0
    distancia_total = 0

    for _ in range(total_instrucoes):
        for distancia in range(6, 0, -1):
            indice_alvo = (posicao_atual + distancia) % 6
            cor_alvo = indice_para_cor[indice_alvo]

            if estoque[cor_alvo] > 0:
                estoque[cor_alvo] -= 1
                distancia_total += distancia
                posicao_atual = indice_alvo
                break

    return distancia_total


caminho_arquivo = Path(__file__).parent / "input.txt"

if caminho_arquivo.exists():
    programa_real = caminho_arquivo.read_text(encoding="utf-8")
    print(f"Distância máxima (Parte 2): {calcular_distancia_maxima(programa_real)}")