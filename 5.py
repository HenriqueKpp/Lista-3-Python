L1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
L2 = [2, 4, 6, 8, 10, 11]

set1 = set(L1)
set2 = set(L2)

intersecao = set1 & set2
print(f"Valores comuns: {intersecao}")

somente_l1 = set1 - set2
print(f"Apenas na L1: {somente_l1}")

somente_l2 = set2 - set1
print(f"Apenas na L2: {somente_l2}")

nao_repetidos = set1 ^ set2
print(f"Elementos não repetidos: {nao_repetidos}")

primeira_sem_segunda = set1 - set2
print(f"L1 sem elementos da L2: {primeira_sem_segunda}")