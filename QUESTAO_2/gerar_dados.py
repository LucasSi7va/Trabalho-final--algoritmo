import random


def gerar_rede(n, m, nome_arquivo):

    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:

        arquivo.write(f"{n} {m}\n")

        for municipio in range(1, n):

            origem = municipio
            destino = municipio + 1
            custo = random.randint(1, 1000)

            arquivo.write(f"{origem} {destino} {custo}\n")

        for i in range(m - (n - 1)):

            origem = random.randint(1, n)
            destino = random.randint(1, n)

            while origem == destino:
                destino = random.randint(1, n)

            custo = random.randint(1, 1000)

            arquivo.write(f"{origem} {destino} {custo}\n")

    print(f"Arquivo {nome_arquivo} gerado com sucesso!")


random.seed(42)

gerar_rede(100, 500, "rede_pequena.txt")

gerar_rede(5000, 25000, "rede_regional.txt")

gerar_rede(50000, 250000, "rede_nacional.txt")