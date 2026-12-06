import re
from collections import deque

def aplicar_botao(valor: int, botao: str) -> int:
    if botao == "oct":
        novo = int(oct(valor)[2:])
    elif botao == "bksp":
        novo = valor // 10
    elif botao.startswith("*"):
        novo = valor * int(botao[1:])
    elif botao.startswith("/"):
        novo = valor // int(botao[1:])
    elif "->" in botao:
        a, b = botao.split("->")
        novo = int(str(valor).replace(a, b))
    else:
        novo = int(str(valor) + botao)

    # Trava de segurança: o visor suporta no máximo 4 dígitos (0 a 9999)
    return valor if novo > 9999 else novo

with open("fumaça.txt", encoding="utf-8") as f:
    botoes = re.findall(r"\[([^\]]+)\]", f.read())

visitados = {0}
fila = deque([0])

while fila:
    atual = fila.popleft()
    for b in botoes:
        proximo = aplicar_botao(atual, b)
        if proximo not in visitados:
            visitados.add(proximo)
            fila.append(proximo)

print("Números distintos alcançáveis:", len(visitados))  # 8738
print("Soma total:", sum(visitados))                     # 40235559