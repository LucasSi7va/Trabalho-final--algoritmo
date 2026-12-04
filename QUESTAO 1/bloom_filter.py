#para receber a quantidade maxima do historico.txt
import math
import hashlib


class BloomFilter:
    def __init__(self, quantidade_esperada , taxa_falsos_positivos):

        self.tamanho = math.ceil(
            -(quantidade_esperada * math.log(taxa_falsos_positivos)) / (math.log(2) ** 2)
        )

        self.quantidade_hash = max(1,round(
            (self.tamanho / quantidade_esperada) * math.log(2)
        ))

        self.bits = bytearray((self.tamanho + 7) // 8)

    def inserir(self, elemento):

        for i in range(self.quantidade_hash):
            data = (elemento + str(i)).encode("utf-8")

            hash_value = hashlib.sha256(data).digest()

            num = int.from_bytes(hash_value, "big")

            posicao = num % self.tamanho

            byte = posicao // 8
            bit = posicao % 8

            self.bits[byte] |= (1 << bit)

    def consultar(self, elemento):

        for i in range(self.quantidade_hash):



            # para gerar posicao
            data = (elemento + str(i)).encode("utf-8")
            hash_value = hashlib.sha256(data).digest()
            num = int.from_bytes(hash_value, "big")
            posicao = num % self.tamanho

            # print("Identificador:", elemento)
            # print("Posição calculada:", posicao)

            byte = posicao // 8
            bit = posicao % 8

            if not (self.bits[byte] & (1 << bit)):
                return False

        return True

