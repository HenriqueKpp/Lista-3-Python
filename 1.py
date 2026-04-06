intervalos = [(1, 4), (2, 5), (7, 9)]

intervalos.sort()

resultado = []

for intervalo in intervalos:
    inicio = intervalo[0]
    fim = intervalo[1]

    if len(resultado) == 0:
        resultado.append((inicio, fim))
        #tem q ser append pq o indice nao foi criado ainda
    else:
        ultimo = resultado[-1]
        #pega o ultimo inserido
        if inicio <= ultimo[1]:
            novo_fim = max(ultimo[1], fim)
            resultado[-1] = (ultimo[0], novo_fim)
        else:
            resultado.append((inicio, fim))

print("Intervalos mesclados:", resultado)