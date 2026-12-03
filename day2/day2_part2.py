from collections import Counter
from pathlib import Path


def calcular_distancia_maxima(programa: str) -> int:
    # Mapeamento por índice para facilitar o cálculo modular (0 a 5)
    indice_para_cor = ["r", "o", "y", "g", "b", "v"]

    # 1. Limpa espaços/quebras de linha e conta quantas vezes cada cor aparece
    letras = "".join(programa.split())
    estoque = Counter(letras)
    total_instrucoes = len(letras)

    # 2. Estado inicial: robô começa no 'r' (índice 0)
    posicao_atual = 0
    distancia_total = 0

    # 3. Executa exatamente a mesma quantidade de movimentos do programa original
    for _ in range(total_instrucoes):
        # 4. Testa os saltos do maior (6) para o menor (1)
        for distancia in range(6, 0, -1):
            indice_alvo = (posicao_atual + distancia) % 6
            cor_alvo = indice_para_cor[indice_alvo]

            # 5. Se houver essa cor no estoque, consome uma unidade e avança
            if estoque[cor_alvo] > 0:
                estoque[cor_alvo] -= 1
                distancia_total += distancia
                posicao_atual = indice_alvo
                break

    return distancia_total


# Validando com os exemplos da Parte 2
print(calcular_distancia_maxima("rybryb"))              # Saída: 32
print(calcular_distancia_maxima("vrvbvg"))              # Saída: 33
print(calcular_distancia_maxima("groovyyoyo"))          # Saída: 55
print(calcular_distancia_maxima("roygbvroygbvroygbv"))  # Saída: 103

# Lendo o arquivo de entrada real
caminho_arquivo = Path(__file__).parent / "input.txt"

if caminho_arquivo.exists():
    programa_real = caminho_arquivo.read_text(encoding="utf-8")
    print(f"Distância máxima (Parte 2): {calcular_distancia_maxima(programa_real)}")