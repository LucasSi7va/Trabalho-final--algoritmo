from bloom_filter import BloomFilter
from database import cursor , conexao
from configuracao import carregar
import time

def contar_identificadores(caminho):
    """Conta as linhas do historico lendo em blocos, sem carregar o arquivo."""
    total = 0
    terminou_com_quebra = True
    with open(caminho, "rb") as arquivo:
        while True:
            bloco = arquivo.read(1 << 20)
            if not bloco:
                break
            total += bloco.count(b"\n")
            terminou_com_quebra = bloco.endswith(b"\n")
    if not terminou_com_quebra:
        total += 1
    return total

arquivos = carregar()

quantidade_esperada = arquivos["quantidade_esperada"]
if quantidade_esperada is None:
    quantidade_esperada = contar_identificadores(arquivos["historico"])

if quantidade_esperada <= 0:
    raise ValueError("A quantidade deve ser maior que zero.")

#porcetagem maxima de falsos positivos que voce aceita
taxa_falsos_positivos = float(input("Taxa de falsos positivos (%): ")) / 100

if not 0 < taxa_falsos_positivos < 1:
    raise ValueError("Taxa de falsos positivos inválida.")


inicio_carregamento = time.perf_counter()

bloom = BloomFilter(quantidade_esperada, taxa_falsos_positivos)

cursor.execute("DELETE FROM registros")

#Ler histórico e inserir palavras
with open(arquivos["historico"], "r", encoding="utf-8") as arquivo:

    for linha in arquivo:
        identificador = linha.lower().strip()

        if identificador:
            bloom.inserir(identificador)

            cursor.execute(
                "INSERT OR IGNORE INTO registros VALUES (?)",
                (identificador,)
            )

conexao.commit()

fim_carregamento = time.perf_counter()

tempo_carregamento = fim_carregamento - inicio_carregamento


print("Histórico carregado!")


total_consultas = 0
consultas_dispensadas = 0
verificacoes_definitivas = 0
falsos_positivos = 0
tempo_consultas = 0


print("\n===== MENU DE CONSULTAS =====")
print("1 - Consulta individual")
print("2 - Consulta em lote")

opcao = input("Escolha uma opção: ")


if opcao == "1":
    identificador = input("Digite o identificador: ").strip().lower()

    inicio_consultas = time.perf_counter()

    total_consultas += 1


    print(f"\n{identificador.upper()}")


    if bloom.consultar(identificador):
        print("Classificação: POSSIVELMENTE_CONHECIDO")
        verificacoes_definitivas += 1

        cursor.execute(
            "SELECT 1 FROM registros WHERE identificador = ?",
            (identificador,)
        )

        resultado = cursor.fetchone()

        if resultado is not None:
            print("Verificação definitiva: ENCONTRADO")
        else:
            print("Verificação definitiva: NÃO_ENCONTRADO")
            falsos_positivos += 1

    else:
        print("Classificação: DEFINITIVAMENTE_DESCONHECIDO")
        print("Verificação definitiva: DISPENSADA")
        consultas_dispensadas += 1

    fim_consultas = time.perf_counter()
    tempo_consultas = fim_consultas - inicio_consultas

elif opcao == "2":

    exibir = input("Exibir resultados? (s/n): ").strip().lower() == "s"

    inicio_consultas = time.perf_counter()

    with open(arquivos["consultas"], "r", encoding="utf-8") as arquivo:

        for linha in arquivo:
            identificador = linha.strip().lower()

            if not identificador:
                continue

            total_consultas += 1

            if exibir:
                print(f"\n{identificador.upper()}")

            if bloom.consultar(identificador):

                if exibir:
                    print("Classificação: POSSIVELMENTE_CONHECIDO")

                verificacoes_definitivas += 1

                cursor.execute(
                    "SELECT 1 FROM registros WHERE identificador = ?", (identificador,))

                resultado = cursor.fetchone()

                if resultado is not None:

                    if exibir:
                        print("Verificação definitiva: ENCONTRADO")


                else:

                    if exibir:
                        print("Verificação definitiva: NÃO_ENCONTRADO")

                    falsos_positivos += 1

            else:

                if exibir:
                    print("Classificação: DEFINITIVAMENTE_DESCONHECIDO")
                    print("Verificação definitiva: DISPENSADA")

                consultas_dispensadas += 1

    fim_consultas = time.perf_counter()
    tempo_consultas = fim_consultas - inicio_consultas

else:
    print("Opção inválida.")
    conexao.close()
    raise SystemExit

taxa_real_falsos_positivos = 0

total_desconhecidos = falsos_positivos + consultas_dispensadas

if total_desconhecidos > 0:
    taxa_real_falsos_positivos = (falsos_positivos / total_desconhecidos) * 100

# medindo o consumo de memorias
memoria_mb = len(bloom.bits) / (1024 ** 2)


print("\nCONFIGURAÇÃO")
print(f"Quantidade esperada: {quantidade_esperada}")
print(f"Taxa desejada: {taxa_falsos_positivos * 100:.2f}%")

print("\nMONITORAMENTO")
print(f"Total de consultas: {total_consultas}")
print(f"Consultas dispensadas: {consultas_dispensadas}")
print(f"Verificações definitivas: {verificacoes_definitivas}")
print(f"alarmes falsos: {falsos_positivos}")


print(f"taxa observada de alarmes falsos: {taxa_real_falsos_positivos:.2f}%")

print("\nTEMPO")
print(f"Tempo de carregamento: {tempo_carregamento:.6f} segundos")
print(f"Tempo de consultas: {tempo_consultas:.6f} segundos")


print("\n CUSTO DE MEMORIA")

print(f"Memória utilizada: {memoria_mb:.6f} MiB")

conexao.close()