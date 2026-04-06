expressao = input("Digite a expressão: ")

pilha = []

erro = False

for simbolo in expressao:
    if simbolo == "(":
        pilha.append(simbolo)
    elif simbolo == ")":
        if len(pilha) == 0:
            erro = True
            break
        else:
            pilha.pop()

if len(pilha) != 0:
    erro = True

if erro:
    print("Erro")
else:
    print("OK")