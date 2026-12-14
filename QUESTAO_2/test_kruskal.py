import unittest
from kruskal import Kruskal


class TestKruskal(unittest.TestCase):

    def test_rede_pequena(self):

        n = 4

        arestas = [
            (1, 2, 2),
            (1, 3, 3),
            (2, 4, 4),
            (3, 4, 6),
            (1, 4, 8)
        ]

        selecionadas, custo_total, historico, uf = Kruskal(n, arestas)

        self.assertEqual(custo_total, 9)
        self.assertEqual(len(selecionadas), 3)
        self.assertEqual(uf.grupos, 1)

    def test_rede_desconectada(self):
        n = 5

        arestas = [
            (1, 2, 2),
            (2, 3, 3),
            (4, 5, 4)
        ]

        selecionadas, custo_total, historico, uf = Kruskal(n, arestas)

        self.assertEqual(custo_total, 9)
        self.assertEqual(len(selecionadas), 3)
        self.assertEqual(uf.grupos, 2)

        self.assertNotEqual(uf.find(1), uf.find(5))


    def test_conexoes_mesmo_custo(self):

        n = 4

        arestas = [
            (1, 2, 5),
            (2, 3, 5),
            (3, 4, 5),
            (4, 1, 5)
        ]

        selecionadas, custo_total, historico, uf = Kruskal(n, arestas)

        self.assertEqual(custo_total, 15)
        self.assertEqual(len(selecionadas), 3)
        self.assertEqual(uf.grupos, 1)



if __name__ == "__main__":
    unittest.main()

