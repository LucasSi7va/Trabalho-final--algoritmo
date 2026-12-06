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

    def _posicoes(self, elemento):
        # UM hash so; as k posicoes saem por double hashing (Kirsch-Mitzenmacher)
        digest = hashlib.blake2b(elemento.encode("utf-8"), digest_size=16).digest()
        h1 = int.from_bytes(digest[:8], "little")
        h2 = int.from_bytes(digest[8:], "little") | 1
        return h1, h2

    def inserir(self, elemento):
        m = self.tamanho
        bits = self.bits          # atributo dentro do laco e lento, liga em local

        h1, h2 = self._posicoes(elemento)
        pos = h1 % m

        for _ in range(self.quantidade_hash):
            bits[pos >> 3] |= 1 << (pos & 7)
            pos = (pos + h2) % m

    def consultar(self, elemento):
        m = self.tamanho
        bits = self.bits

        h1, h2 = self._posicoes(elemento)
        pos = h1 % m

        for _ in range(self.quantidade_hash):
            if not (bits[pos >> 3] & (1 << (pos & 7))):
                return False
            pos = (pos + h2) % m

        return True