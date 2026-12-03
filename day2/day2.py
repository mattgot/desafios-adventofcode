from pathlib import Path

def calcular_distancia(programa: str) -> int:
    cores = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    posicao_atual = cores["r"]
    distancia_total = 0

    # "".join(programa.split()) remove quebras de linha no início, meio ou fim
    for cor in "".join(programa.split()):
        destino = cores[cor]
        if destino > posicao_atual:
            passos = destino - posicao_atual
        else:
            passos = 6 - posicao_atual + destino

        distancia_total += passos
        posicao_atual = destino

    return distancia_total

caminho_arquivo = Path(__file__).parent / "input.txt"

try:
    programa_real = caminho_arquivo.read_text(encoding="utf-8")
    resultado = calcular_distancia(programa_real)
    print(f"Distância total percorrida: {resultado}")
except FileNotFoundError:
    print(f"Arquivo não encontrado em: {caminho_arquivo}")
    print("Crie o arquivo 'input.txt' na mesma pasta do script e cole sua entrada nele.")