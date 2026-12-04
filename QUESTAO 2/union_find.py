from xml.dom import minicompat


class UnionFind:

    def __init__(self, vertices):

        self.pai = {}
        self.tamanho = {}
        self.quantidade_grupos = len(vertices)

        for vertices in vertices:

            self.pai[vertices] = vertices
            self.tamanho[vertices] = 1


# Path Compression
# Ela diminui a quantidade de operações necessarias nas proximas consultas, fazendo os municípios
# percorridos apontarem diretamente para seu representante
    def find(self, vertice):

        if self.pai[vertice] != vertice:

          self.pai[vertice] = self.find(self.pai[vertice])

        return self.pai[vertice]


    def union(self, vertice1, vertice2):

        raiz1 = self.find(vertice1)
        raiz2 = self.find(vertice2)

        if raiz1 == raiz2:
            return False

        if self.tamanho[raiz1] < self.tamanho[raiz2]:

            raiz1 , raiz2 = raiz2 , raiz1

        self.pai[raiz2] = raiz1

        self.tamanho[raiz1] += self.tamanho[raiz2]

        self.quantidade_grupos -= 1

        return True


    def obter_grupo(self, vertice):

        raiz = self.find(vertice)

        grupo = []

        for municipio in self.pai:

            if self.find(municipio) == raiz:
                grupo.append(municipio)

        return grupo

    def obter_todos_grupos(self):

        grupos = {}

        for municipio in self.pai:

            raiz = self.find(municipio)

            if raiz not in grupos:
                grupos[raiz] = []

            grupos[raiz].append(municipio)

        return grupos


    def conectados(self, municio1 , municipio2):

        return self.find(municio1) == self.find(municipio2)



# # TESTANDO
#
#
# municipios = [1, 2 , 3 ,4 ]
# print(municipios)
#
# uf = UnionFind(municipios)
# print(f"Grupos iniciais {uf.quantidade_grupos}")
#
# print("1 , 2")
# uf.union(1 , 2)
# print(f"Grupos restantes: {uf.quantidade_grupos}")
#
# print("1 , 3")
# uf.union(1 , 3)
# print(f"Grupos restantes {uf.quantidade_grupos}")
#
#
# print("2 , 3")
# uf.union(2 , 3)
# print(f"Grupos restantes {uf.quantidade_grupos}")
#
#
# print("2 , 4")
# uf.union(2 , 4)
# print(f"Grupos restantes {uf.quantidade_grupos}")
#
#
#
# print(f"Pais: {uf.pai}")
