import hashlib
import math

from more_itertools.recipes import consume

# # Definir o identificador
# identificador = "HIST-000000000"
#
# # Gerar o hash do identificador em 32 bytes
# resultado = hashlib.sha256(identificador.encode()).digest()
#
# # Converter os bytes do hash em um número inteiro
# numero = int.from_bytes(resultado, "big")
#
# # Encontrar a posição global dentro do vetor de 16 bits
# posicao = 13 % 16
#
# print(posicao)
#
# # Encontrar o byte em que está a posição
# byte = posicao // 8
#
# print(f"Byte: {byte}")
#
# # Encontrar a posição do bit dentro do byte
# bit = posicao % 8
#
# print(f"Bit: {bit}")
#
# # Realizar o deslocamento para criar a máscara
# mascara = 1 << bit
#
# print(f"Deslocamento de bits: {mascara:08b}")
#
# # Simular um byte com bits anteriormente marcados
# byte_original = 0b00001001
#
# # Aplicar o operador OR para marcar o novo bit
# # sem apagar os bits anteriormente marcados
# byte_atualizado = byte_original | mascara
# print(format(byte_atualizado, "08b"))
#
# # verifica se esta marcado
# consulta = byte_atualizado & mascara
#
# # Exibir o resultado em binário
# print(format(consulta, "08b"))
#
#
# #============================================= bytearray real =============================================#

# print("\n\n bytearray real")
#
# vetor = bytearray(2)
#
# identificador = "HIST-000000000"
#
# resultado = hashlib.sha256(identificador.encode()).digest()
#
# numero = int.from_bytes(resultado, "big")
#
# posicao = numero % 16
#
# byte = posicao // 8
#
# bit = posicao % 8
#
# mascara = 1 << bit
#
# # marcando o bit com operador or
# vetor[byte] |= mascara
#
# print(vetor)
#
# consulta = vetor[byte] & mascara
#
# print(f"{consulta:08b}")
# if consulta == 0:
#     print("Bit marcado")
#
# else:
#     print("Bit nao marcado")

#============================================= fazendo agora em 3 hashes =============================================#


#
# identificador = "HIST-000000000"
#
# # quantidade de identificadores
# n = 5000
#
# # taxa desejada de falsos positivos
# p = 0.05
#
#
# # formula para saber tamanho logico do vetor de bits
# m = math.ceil(
#     -(n * math.log(p) / (math.log(2) ** 2))
# )
#
# # para saber a quantidade de bytes
# quantidades_bytes = math.ceil(m / 8)
#
# # para armazenar os 8 bits
# vetor = bytearray(quantidades_bytes)
#
#
# # formula para saber quantidade de hash
# k = max(1, round((m / n) * math.log(2)))
#
# print(k)
#
#
# for i in range(k):
#
#     # criar uma variação de identificador
#     valor = f"{identificador} : {i}"
#
#     resultado = hashlib.sha256(valor.encode()).digest()
#
#     numero = int.from_bytes(resultado , "big")
#
#     posicao = numero % m
#
#     print(f"posicao: {posicao}")
#
#
#     byte = posicao // 8
#     print(f"posição do byte: {byte}")
#
#     bit = posicao % 8
#     print(f"posição do bit: {bit}")
#
#
#     mascara = 1 << bit
#
#     vetor[byte] |= mascara
#
#     consulta = vetor[byte] & mascara
#
#     print(f"mascara: {mascara:08b}")
#     print(f"Consulta: {consulta:08b}")


#============================================= aprendendo p taxa desejada de falsos positivos  =============================================#

# p = 0
#
# if not 0 < p < 1:
#     raise ValueError("Taxa de falsos positivo nao pode ser abaixo de 0! vetor infinito")
#
# print(math.log(p))
#
#
# # implementação da formula para calcular m (Tamanho necessario do vetor em bits)
#
# import math
#
# n = 5000
# p = 0.05
#
# m = math.ceil(
#     -(n * math.log(p)) / (math.log(2) ** 2)
# )
#
# print(m)