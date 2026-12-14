from union_find import UnionFind

def Kruskal(n , arestas):

    uf = UnionFind(n)

    arestas_ordenada = sorted(arestas , key=lambda x: x[2])

    arestas_selecionada = []
    custo_total = 0
    historico = []

    for origem , destino , custo in arestas_ordenada:

        if uf.union(origem , destino):
            arestas_selecionada.append((origem , destino , custo))
            custo_total += custo
            historico.append((origem, destino, custo, uf.grupos))

        if len(arestas_selecionada) == n - 1:
            break


    return arestas_selecionada , custo_total , historico , uf