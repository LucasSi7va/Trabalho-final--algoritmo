import argparse
import os
import random


CUSTO_MINIMO = 3
CUSTO_MAXIMO = 13

DESLOCAMENTO_SEMENTE = 2026

PASTA_PADRAO = "dados"

CENARIOS = [
    ("A", "rede_a.txt", 100, 500),
    ("B", "rede_b.txt", 5000, 25000),
    ("C", "rede_c.txt", 50000, 250000),
]

# Rede desconectada: três blocos sem nenhuma ligação entre si.
BLOCOS_DESCONECTADA = [400, 300, 300]
CONEXOES_DESCONECTADA = 1494
ARQUIVO_DESCONECTADA = "rede_desconectada.txt"


def semente_padrao(n):
    return n + DESLOCAMENTO_SEMENTE


def maximo_de_conexoes(n):
    """Quantidade de pares distintos de municípios."""
    return n * (n - 1) // 2


def gerar_rede_conexa(n, m, semente):
    """Gera uma rede conectada com n municípios e m conexões."""

    if n < 1:
        raise ValueError("a rede precisa de pelo menos um município")

    if m < n - 1:
        raise ValueError(
            f"{m} conexões não bastam para conectar {n} municípios: "
            f"são necessárias ao menos {n - 1}"
        )

    if m > maximo_de_conexoes(n):
        raise ValueError(
            f"{n} municípios comportam no máximo {maximo_de_conexoes(n)} conexões"
        )

    sorteio = random.Random(semente)

    arestas = []
    existentes = set()

    # Árvore aleatória: cada município se liga a um de numeração menor.
    for destino in range(2, n + 1):

        origem = sorteio.randint(1, destino - 1)

        arestas.append((origem, destino, sorteio.randint(CUSTO_MINIMO, CUSTO_MAXIMO)))
        existentes.add((origem, destino))

    # Conexões adicionais. O custo só é sorteado depois dos descartes.
    while len(arestas) < m:

        a = sorteio.randint(1, n)
        b = sorteio.randint(1, n)

        if a == b:
            continue

        par = (min(a, b), max(a, b))

        if par in existentes:
            continue

        existentes.add(par)
        arestas.append(par + (sorteio.randint(CUSTO_MINIMO, CUSTO_MAXIMO),))

    sorteio.shuffle(arestas)

    return arestas


def gerar_rede_desconectada(blocos, m, semente):

    if len(blocos) < 2:
        raise ValueError("uma rede desconectada precisa de pelo menos dois blocos")

    n = sum(blocos)

    minimo = sum(tamanho - 1 for tamanho in blocos)
    maximo = sum(maximo_de_conexoes(tamanho) for tamanho in blocos)

    if not (minimo <= m <= maximo):
        raise ValueError(
            f"blocos {blocos} comportam de {minimo} a {maximo} conexões"
        )

    sorteio = random.Random(semente)

    # Faixa de numeração de cada bloco.
    faixas = []
    inicio = 1

    for tamanho in blocos:
        faixas.append((inicio, inicio + tamanho - 1))
        inicio += tamanho

    arestas = []
    existentes = set()

    # Árvore aleatória dentro de cada bloco.
    for primeiro, ultimo in faixas:

        for destino in range(primeiro + 1, ultimo + 1):

            origem = sorteio.randint(primeiro, destino - 1)

            arestas.append((origem, destino, sorteio.randint(CUSTO_MINIMO, CUSTO_MAXIMO)))
            existentes.add((origem, destino))

    # Conexões adicionais, sempre internas a um bloco.
    disponiveis = [faixa for faixa in faixas if faixa[1] > faixa[0]]

    while len(arestas) < m:

        primeiro, ultimo = disponiveis[sorteio.randrange(len(disponiveis))]

        a = sorteio.randint(primeiro, ultimo)
        b = sorteio.randint(primeiro, ultimo)

        if a == b:
            continue

        par = (min(a, b), max(a, b))

        if par in existentes:
            continue

        existentes.add(par)
        arestas.append(par + (sorteio.randint(CUSTO_MINIMO, CUSTO_MAXIMO),))

    sorteio.shuffle(arestas)

    return n, arestas


def gravar(caminho, n, arestas):

    pasta = os.path.dirname(caminho)

    if pasta:
        os.makedirs(pasta, exist_ok=True)

    with open(caminho, "w", encoding="utf-8") as arquivo:

        arquivo.write(f"{n} {len(arestas)}\n")

        for origem, destino, custo in arestas:
            arquivo.write(f"{origem} {destino} {custo}\n")

    print(f"{caminho}: {n} municípios, {len(arestas)} conexões")


def caminho_em(pasta, nome):
    if os.path.isabs(pasta):
        return os.path.join(pasta, nome)

    return os.path.join(os.path.dirname(os.path.abspath(__file__)), pasta, nome)


def gerar_cenarios(pasta):
    for rotulo, nome, n, m in CENARIOS:

        print(f"Cenário {rotulo}")

        arestas = gerar_rede_conexa(n, m, semente_padrao(n))
        gravar(caminho_em(pasta, nome), n, arestas)


def gerar_desconectada(pasta):
    print(f"Rede desconectada, blocos de {BLOCOS_DESCONECTADA}")

    n, arestas = gerar_rede_desconectada(
        BLOCOS_DESCONECTADA,
        CONEXOES_DESCONECTADA,
        semente_padrao(sum(BLOCOS_DESCONECTADA)),
    )

    gravar(caminho_em(pasta, ARQUIVO_DESCONECTADA), n, arestas)


def main():
    analisador = argparse.ArgumentParser(
        description="Gera os conjuntos de dados do sistema Conecta Brasil."
    )

    analisador.add_argument("--n", type=int, help="quantidade de municípios")
    analisador.add_argument("--m", type=int, help="quantidade de conexões")
    analisador.add_argument("--semente", type=int, help="semente do sorteio")
    analisador.add_argument("--saida", help="arquivo a ser gravado")
    analisador.add_argument(
        "--pasta",
        default=PASTA_PADRAO,
        help=f"pasta dos cenários (padrão: {PASTA_PADRAO})",
    )
    analisador.add_argument(
        "--desconectada",
        action="store_true",
        help="gera a rede propositalmente inviável",
    )
    analisador.add_argument(
        "--tudo",
        action="store_true",
        help="gera os cenários e a rede desconectada",
    )

    argumentos = analisador.parse_args()

    # Rede avulsa, informada pela linha de comando.
    if argumentos.n is not None or argumentos.m is not None:

        if argumentos.n is None or argumentos.m is None:
            analisador.error("--n e --m devem ser usados juntos")

        semente = argumentos.semente

        if semente is None:
            semente = semente_padrao(argumentos.n)

        caminho = argumentos.saida

        if caminho is None:
            caminho = caminho_em(argumentos.pasta, f"rede_{argumentos.n}.txt")

        print(f"Rede avulsa, semente {semente}")

        arestas = gerar_rede_conexa(argumentos.n, argumentos.m, semente)
        gravar(caminho, argumentos.n, arestas)

        return

    if argumentos.tudo:
        gerar_cenarios(argumentos.pasta)
        gerar_desconectada(argumentos.pasta)

    elif argumentos.desconectada:
        gerar_desconectada(argumentos.pasta)

    else:
        gerar_cenarios(argumentos.pasta)


if __name__ == "__main__":
    main()
