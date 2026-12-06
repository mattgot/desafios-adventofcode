def min_instrucoes(codigo: str) -> int:
    n = len(codigo)
    for k in range(1, n + 1):
        valido = True
        for resto in range(k):
            cor_fixa = None
            # Percorre os índices resto, resto+k, resto+2k...
            for i in range(resto, n, k):
                ch = codigo[i]
                if ch != "?":
                    if cor_fixa is None:
                        cor_fixa = ch
                    elif cor_fixa != ch:
                        valido = False
                        break
            if not valido:
                break
        if valido:
            return k
    return n

with open("cores.txt", encoding="utf-8") as f:
    # split() sem argumentos quebra por qualquer espaço ou quebra de linha,
    # e "".join(...) cola tudo em uma única string sem espaços
    codigo_gigante = "".join(f.read().split())

print("Tamanho do código:", len(codigo_gigante))        # 20000
print("Mínimo de instruções:", min_instrucoes(codigo_gigante))  # 1705