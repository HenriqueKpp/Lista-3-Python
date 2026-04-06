limite = 1000

lista = [1] * limite

lista[0] = 0
lista[1] = 0

for i in range(2, limite):
    if lista[i] == 1:
        for j in range(i * 2, limite, i):
            lista[j] = 0

print("Números primos:")

for i in range(2, limite):
    if lista[i] == 1:
        print(i, end=" ")