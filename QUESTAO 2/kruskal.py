from union_find import UnionFind


def kruskal(municipios, arestas):

    uf = UnionFind(municipios)

    arvore_minima = []
    custo_total = 0
    historico = []

    arestas.sort(key=lambda aresta: aresta[2])

    for origem, destino, custo in arestas:

           raiz1 = uf.find(origem)
           raiz2 = uf.find(destino)

           if uf.union(origem, destino):

            arvore_minima.append((origem, destino, custo))

            custo_total += custo

            historico.append({
                  "origem": origem ,
                  "destino": destino ,
                  "custo": custo ,
                  "grupo1" : raiz1 ,
                  "grupo2": raiz2,
                  "grupos_restantes": uf.quantidade_grupos
              })

    conectada = uf.quantidade_grupos == 1

    grupos = uf.obter_todos_grupos()

    return arvore_minima, custo_total, conectada, grupos, historico, uf