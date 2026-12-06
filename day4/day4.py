def min_instrucoes(codigo: str) -> int:
    n = len(codigo)
    for k in range(1, n + 1):
        valido = True
        for resto in range(k):
            cores_conhecidas = {c for c in codigo[resto::k] if c != "?"}
            if len(cores_conhecidas) > 1:
                valido = False
                break
        if valido:
            return k
    return n

with open("cores.txt", encoding="utf-8") as f:
    codigos = [linha.strip() for linha in f if linha.strip()]

total = sum(min_instrucoes(c) for c in codigos)
print(total)  