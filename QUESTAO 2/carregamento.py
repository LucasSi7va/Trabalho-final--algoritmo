def carregar_rede(caminho):

    arestas = []

    with open(caminho, "r" , encoding="utf-8") as arquivo:

        n, m = map(int, arquivo.readline().split())

        if n <= 0 or m < 0:
            raise ValueError("Quantidade de dados inválida")


        municipios = list(range(1 , n + 1))

        for i in range(m):

            origem, destino , custo = map(
                int , arquivo.readline().split()
            )

            if not (1 <= origem <= n):
                raise ValueError("Origem invalida")

            if not (1 <= destino <= n):
                raise ValueError("Destino invalida")

            if custo <= 0:
                raise ValueError("Custo invalido")


            arestas.append((origem, destino , custo))


        if arquivo.read().strip():
            raise ValueError("Quantidade de conexões incorreta. ")

    return municipios, arestas