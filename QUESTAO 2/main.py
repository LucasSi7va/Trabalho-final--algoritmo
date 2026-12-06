import time
import resource
from kruskal import kruskal
from carregamento import carregar_rede
from relatorio import gerar_historico

inicio = time.perf_counter()

municipios , arestas = carregar_rede("rede.txt")

arvore_minima, custo_total, conectada, grupos, historico, uf = kruskal(
    municipios, arestas
)

tempo_total = time.perf_counter() - inicio
memoria_mib = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024

custo_todas_conexoes = 0

for origem , destino , custo in arestas:

    custo_todas_conexoes += custo

print("=== CONECTA BRASIL ===")
print()

print(f"Municípios analisados: {len(municipios)}")
print(f"Conexões disponíveis: {len(arestas)}")
print()

if conectada:

    print("Conexões selecionadas:")
    print()

    for origem , destino , custo in arvore_minima:

        print(f"{origem} - {destino} | Custo: {custo}")

    economia = custo_todas_conexoes - custo_total

    economia_percentual = 0

    if custo_todas_conexoes > 0:

        economia_percentual = (economia / custo_todas_conexoes) * 100

    print()
    print("----------------------------")
    print()

    print(f"Total de conexões: {len(arvore_minima)}")
    print(f"Custo total: {custo_total}")
    print()

    print(f"Custo de todas as conexões: {custo_todas_conexoes}")
    print(f"Economia obtida: {economia}")

    percentual = f"{economia_percentual:.2f}".replace("." , ",")

    print(f"Economia percentual: {percentual}%")
    print()

    print("Situação: REDE COMPLETAMENTE CONECTADA")

else:

    print("Situação: PROJETO INVIÁVEL")
    print()

    print("Grupos desconectados:")

    for grupo in grupos.values():
        print(grupo)

print()

print(f"Conexões descartadas: {len(arestas) - len(arvore_minima)}")
print(f"Tempo de processamento: {tempo_total:.6f} segundos")
print(f"Memória utilizada: {memoria_mib:.2f} MiB")

gerar_historico(historico)

print()
print("=== CONSULTA DE CONECTIVIDADE ===")
print()
print("Informe dois municípios separados por espaço. ENTER encerra.")

while True:

    try:
        linha = input("> ")

    except EOFError:
        break

    if not linha.strip():
        break

    valores = linha.split()

    if len(valores) != 2:
        print("Informe exatamente dois municípios.")
        continue

    try:
        primeiro = int(valores[0])
        segundo = int(valores[1])

    except ValueError:
        print("Os municípios devem ser números inteiros.")
        continue

    if not (1 <= primeiro <= len(municipios)) or not (1 <= segundo <= len(municipios)):
        print(f"Os municípios devem estar entre 1 e {len(municipios)}.")
        continue

    if uf.conectados(primeiro , segundo):
        print(f"{primeiro} e {segundo}: CONECTADOS")

    else:
        print(f"{primeiro} e {segundo}: NÃO CONECTADOS")
