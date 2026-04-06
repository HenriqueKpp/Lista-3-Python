numeros = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

frequencia = {}

for n in numeros:
    if n in frequencia:
        frequencia[n] += 1
    else:
        frequencia[n] = 1

print("Números que aparecem pelo menos 3 vezes:")

for numero in frequencia:
    if frequencia[numero] >= 3:
        print(numero)