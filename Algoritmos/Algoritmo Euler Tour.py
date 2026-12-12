def roda(vertice):
    visitados.add(vertice)
    euler.append(vertice)
    for destino in listaAdj[vertice]:
        if( destino not in visitados ):
            roda(destino)
    euler.append(vertice)

listaAdj = [[1],[2],[0]]
euler = []
visitados = set()
roda(0)
print(euler)