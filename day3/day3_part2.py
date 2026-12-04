from pathlib import Path

def contar_todos_quadrados(caminho_arquivo: Path) -> int:
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        grade = [linha.strip() for linha in f if linha.strip()]

    arvores = {
        (r, c)
        for r, linha in enumerate(grade)
        for c, caractere in enumerate(linha)
        if caractere == "#"
    }

    lista_arvores = list(arvores)
    contagem_lados = 0

    for i, (r1, c1) in enumerate(lista_arvores):
        for j, (r2, c2) in enumerate(lista_arvores):
            if i == j:
                continue

            dr = r2 - r1
            dc = c2 - c1

            p3 = (r2 - dc, c2 + dr)
            p4 = (r1 - dc, c1 + dr)

            if p3 in arvores and p4 in arvores:
                contagem_lados += 1

    return contagem_lados // 4


if __name__ == "__main__":
    caminho_mapa = Path(__file__).parent / "mapa.txt"
    resultado = contar_todos_quadrados(caminho_mapa)
    print(f"Total de quadrados encontrados (Parte 2): {resultado}")