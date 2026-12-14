import time

from bloom_filter import BloomFilter
from database import *

historico = "historico.txt"
consulta = "consultas.txt"


# # definir quantidade esperada
# n = int(input("digite a quantidade esperada: "))
#

n = 0

with open(historico , "r", encoding="utf-8") as identificadores:

    for identificador in identificadores:

       if identificador.strip():
            n += 1


#taxa de falsos positivos
falso_positivo = float(input("digite a porcetagem de falsos-positivos: "))

p = falso_positivo / 100

if not 0 < p < 1:
    raise ValueError("nao pode ser abaixo de 0 e acima de 100")

conexao_ao_banco()

inicio_carregamento = time.perf_counter()

filter = BloomFilter(n , p)

with open(historico, "r", encoding="utf-8") as identificadores:
    for identificador in identificadores:
        identificador = identificador.strip()
        if identificador:
            filter.adicionar(identificador)

tempo_carregamento = time.perf_counter() - inicio_carregamento
memoria_vetor_bytes = len(filter.vetor)


inicio_consulta = time.perf_counter()

total_consultas = 0
consulta_ao_sqlite = 0
consultas_dispensadas = 0
falsos_positivos = 0

with open(consulta , "r", encoding="utf-8") as consultas:
    for consulta in consultas:

        consulta = consulta.strip()

        if not consulta:
            continue

        total_consultas += 1

        print(f"\n{consulta}")

        if not filter.consulta_filtro(consulta):
            consultas_dispensadas += 1
            print("Classificação: DEFINITIVAMENTE_DESCONHECIDO")
            print("Verificação definitiva: DISPENSADA")


        else:
            consulta_ao_sqlite += 1
            print(" Classificação: POSSIVELMENTE_CONHECIDO")
            if not consultar(consulta):
                falsos_positivos += 1

tempo_consultas = time.perf_counter() - inicio_consulta

negativos_reais = falsos_positivos + consultas_dispensadas

if negativos_reais:
    taxa_real_falsos_positivos = falsos_positivos / negativos_reais
else:
    taxa_real_falsos_positivos = 0


print("\n===== AVALIAÇÃO EXPERIMENTAL =====")
print(f"Taxa desejada de alarmes falsos: {p:.2%}")

print(f"Memória ocupada: {memoria_vetor_bytes / (1024 ** 2):.6f} MiB")
print(f"Tempo de processamento do histórico: {tempo_carregamento:.4f}s")
print(f"Tempo de execução das consultas: {tempo_consultas:.4f}s")
print(f"Quantidade de consultas dispensadas: {consultas_dispensadas}")
print(f"Quantidade de verificações definitivas: {consulta_ao_sqlite}")
print(f"Quantidade de alarmes falsos: {falsos_positivos}")
print(f"Taxa observada de alarmes falsos: {taxa_real_falsos_positivos:.4%}")