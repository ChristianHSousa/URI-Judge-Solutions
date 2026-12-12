import sys
sys.setrecursionlimit(10**6)

memo = {}
def dfs(grafo, vertice, final, visitados, custo_atual, custo_limite, vertices):
    estado = (vertice, custo_atual, frozenset(visitados))

    if estado in memo:
        return memo[estado]

    melhor = [vertice]

    if vertice not in visitados:
        visitados.add(vertice)
        for vizinho, custo in grafo[vertice]:
            if custo + custo_limite > custo_atual:
                continue

            if vizinho in visitados:
                continue

            visitados.add(vizinho)
            caminho = dfs(grafo, vizinho, final, visitados, custo_atual+custo, custo_limite,vertices+1)

            if (len(caminho) + 1) > len(melhor):
                melhor = [vertice] + caminho
                print(melhor)

            visitados.remove(vizinho)
    memo[estado] = melhor
    return melhor

vertices, arestas, tempo = map(int, input().split())
grafo = [[] for _ in range(vertices)]

melhor_caso = [-1, []]
resultado = []
for _ in range(arestas):
    a, b, peso = map(int, input().split())
    grafo[a-1].append([b-1, peso])

visitados = set()
resultado = dfs(grafo,0,vertices-1,visitados,0,tempo,0)
print(len(resultado))
print(*resultado)