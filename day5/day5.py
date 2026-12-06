import re

def aplicar_botao(valor: int, botao: str) -> int:
    if botao == "oct":
        return int(oct(valor)[2:])
    if botao == "bksp":
        return valor // 10
    if botao.startswith("*"):
        return valor * int(botao[1:])
    if botao.startswith("/"):
        return valor // int(botao[1:])
    if "->" in botao:
        a, b = botao.split("->")
        return int(str(valor).replace(a, b))
    # Caso [A]: anexa o dígito (ou substitui o 0 inicial)
    return int(str(valor) + botao)

with open("fumaça.txt", encoding="utf-8") as f:
    botoes = re.findall(r"\[([^\]]+)\]", f.read())

alcancados = {0}
fronteira = {0}

for _ in range(3):
    proxima_fronteira = set()
    for val in fronteira:
        for b in botoes:
            novo_val = aplicar_botao(val, b)
            if novo_val not in alcancados:
                alcancados.add(novo_val)
                proxima_fronteira.add(novo_val)
    fronteira = proxima_fronteira

print("Números distintos:", len(alcancados))  # 91
print("Soma total:", sum(alcancados))         # 25131