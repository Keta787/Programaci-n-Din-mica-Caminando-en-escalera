def formas_escaleras(n):
    resultados = []

    def backtrack(restante, camino):
        if restante == 0:
            resultados.append(tuple(camino))
            return
        if restante < 0:
            return

        for paso in [1, 2, 3]:
            camino.append(paso)
            backtrack(restante - paso, camino)
            camino.pop()

    backtrack(n, [])
    return resultados



Escaleras = int(input("Ingrese el número de escalones: "))
formas = formas_escaleras(Escaleras)

print("Número de formas:", len(formas))
print(tuple(formas))
