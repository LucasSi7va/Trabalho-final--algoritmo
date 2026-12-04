from tokenize import String

from kruskal import kruskal
from carregamento import carregar_rede
from relatorio import gerar_historico

municipios , arestas = carregar_rede("dados/rede_c.txt")

arvore_minima, custo_total, conectada, grupos, historico = kruskal(
    municipios, arestas
)

custo_todas_conexoes = 0

for origem , destino , custo in arestas:

    custo_todas_conexoes += custo

print("=== CONECTA BRASIL ===")

print(f"Municípios analisados: {len(municipios)}")
print(f"Conexões disponíveis: {len(arestas)}")
opcao = input("Deseja aparecer as conexoes: (s , n)")

if conectada:

    print("Conexões selecionadas: ")


    if opcao == "s":
        for origem , destino , custo in arvore_minima:

            print(f"{origem} - {destino} | Custo: {custo}")

    economia = custo_todas_conexoes - custo_total

    economia_percentual = 0

    if custo_todas_conexoes > 0:

        economia_percentual = (economia / custo_todas_conexoes) * 100

    print("\n ----------------------------------------------------- \n")

    print(f"total de conexões: {len(arvore_minima)}")
    print(f"Custo total: {custo_total}")

    print(f"\n Custo de todas as conexões: {custo_todas_conexoes}")
    print(f"Economia obtida: {economia}")

    percentual = f"{economia_percentual:.2f}".replace("." , ",")

    print(f"Economia percentual: {percentual}%")

    print("Situação: REDE COMPLETAMENTE CONECTADA")

else:
    print("\nSituação: PROJETO INVIÁVEL")

    print("\nGrupos desconectados:")

    for grupo in grupos.values():
        print(grupo)


gerar_historico(historico)