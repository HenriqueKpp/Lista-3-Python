numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
alvo = 5

def verificar(indice, soma):
    if soma == alvo:
        return True
    
    if indice >= len(numeros):
        return False

    if verificar(indice + 1, soma + numeros[indice]):
        return True

    if verificar(indice + 1, soma):
        return True

    return False

if verificar(0, 0):
    print("Existe subconjunto")
else:
    print("Não existe")