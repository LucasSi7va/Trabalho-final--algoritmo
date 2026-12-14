
from kruskal import Kruskal

aresta = []
custo_todas_conexoes = 0
arquivo = "rede.txt"



with open(arquivo, "r", encoding="utf-8") as rede:

    primeira_linha = rede.readline().split()

    n = int(primeira_linha[0])
    m = int(primeira_linha[1])

    for linha in rede:

        valores = linha.split()

        if not valores:
            continue

        origem = int(valores[0])
        destino = int(valores[1])
        custo = int(valores[2])

        aresta.append((origem, destino, custo))

        custo_todas_conexoes += custo


# Execução do Kruskal

arestas_selecionadas, custo_total, historico, uf = Kruskal(n, aresta)



with open("historico.txt", "w", encoding="utf-8") as gerar:

    for origem, destino, custo, grupos in historico:

        gerar.write(f"Conexão: {origem} - {destino}\n")
        gerar.write(f"Custo: {custo}\n")
        gerar.write(f"Grupos independentes restantes: {grupos}\n\n")


# Relatório

print("=== CONECTA BRASIL ===")

print(f"\nMunicípios analisados: {n}")
print(f"Conexões disponíveis: {m}")

print("\nConexões selecionadas:\n")

for origem, destino, custo in arestas_selecionadas:

    print(f"{origem} - {destino} | Custo: {custo}")

print("\n----------------------------")

print(f"\nTotal de conexões: {len(arestas_selecionadas)}")

if uf.grupos == 1:

    economia = custo_todas_conexoes - custo_total

    if custo_todas_conexoes > 0:
        economia_percentual = economia / custo_todas_conexoes * 100
    else:
        economia_percentual = 0

    print(f"Custo total: {custo_total}")

    print(f"\nCusto de todas as conexões: {custo_todas_conexoes}")
    print(f"Economia obtida: {economia}")
    print(f"Economia percentual: {economia_percentual:.2f}%")

    print("\nSituação: REDE COMPLETAMENTE CONECTADA")

else:

    print(f"Custo parcial: {custo_total}")

    print("\nSituação: PROJETO INVIÁVEL")

    grupos_isolados = {}

    for municipio in range(1, n + 1):

        raiz = uf.find(municipio)

        if raiz not in grupos_isolados:
            grupos_isolados[raiz] = []

        grupos_isolados[raiz].append(municipio)

    print(f"\nGrupos independentes restantes: {uf.grupos}")

    for raiz, municipios in grupos_isolados.items():

        print(f"Grupo {raiz}: {municipios}")


print("\n=== CONSULTA DE CONECTIVIDADE ===")

municipio_a = int(input("Digite o primeiro município: "))
municipio_b = int(input("Digite o segundo município: "))

if 1 <= municipio_a <= n and 1 <= municipio_b <= n:

    if uf.find(municipio_a) == uf.find(municipio_b):

        print("Os municípios estão conectados.")

    else:

        print("Os municípios não estão conectados.")

else:

    print("Municípios inválidos.")
