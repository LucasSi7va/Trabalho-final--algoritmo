class UnionFind:

    def __init__(self , n):
        self.parent = list(range(n + 1 ))
        self.size = [1] * (n + 1)
        self.grupos = n


    def find(self , x):
        if self.parent[x] != x:
           self.parent[x] = self.find(self.parent[x])


        return self.parent[x]

    def union(self , x , y):

        raiz_x = self.find(x)
        raiz_y = self.find(y)

        if raiz_x == raiz_y:
            return False


        if self.size[raiz_x] > self.size[raiz_y]:
            self.parent[raiz_y] = raiz_x
            self.size[raiz_x] += self.size[raiz_y]

        else:
            self.parent[raiz_x] = raiz_y
            self.size[raiz_y] += self.size[raiz_x]

        self.grupos -= 1
        return  True



