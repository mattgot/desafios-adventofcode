def contar_quadrados(caminho_arquivo: str) -> int:
    
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        grade = [linha.strip() for linha in f if linha.strip()]

    linhas = len(grade)
    colunas = len(grade[0]) if linhas > 0 else 0
    total_quadrados = 0

    
    for r in range(linhas):
        for c in range(colunas):
            if grade[r][c] == "#":
                
                lado_maximo = min(linhas - 1 - r, colunas - 1 - c)

                for d in range(1, lado_maximo + 1):
                    if (
                        grade[r][c + d] == "#"      
                        and grade[r + d][c] == "#"  
                        and grade[r + d][c + d] == "#"  
                    ):
                        total_quadrados += 1

    return total_quadrados


if __name__ == "__main__":
    resultado = contar_quadrados("mapa.txt")
    print(f"Total de quadrados encontrados: {resultado}")