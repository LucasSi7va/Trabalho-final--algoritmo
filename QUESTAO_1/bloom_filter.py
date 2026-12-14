import math
import hashlib
class BloomFilter:

    def __init__(self, n, p):
        self.n = n
        self.p = p
        self.m = self._formula_de_m()
        self.k = self._formula_k()
        self.vetor = bytearray(math.ceil(self.m / 8))


    def _formula_de_m(self):
        return math.ceil(-(self.n * math.log(self.p) / (math.log(2) ** 2))
    )

    def _formula_k(self):
       return max(1, round((self.m / self.n) * math.log(2)))

    def gerar_hash(self , identificador , i):
        valor = f"{identificador} : {i}"

        resultado = hashlib.sha256(valor.encode().strip()).digest()

        numero = int.from_bytes(resultado, "big")

        posicao = numero % self.m

        return posicao

    def adicionar(self, identificador):
        for i in range(self.k):
            posicao = self.gerar_hash(identificador, i)

            byte = posicao // 8

            bit = posicao % 8

            mascara = 1 << bit

            self.vetor[byte] |= mascara

    def consulta_filtro(self , consulta):

        for i in range(self.k):

            posicao = self.gerar_hash(consulta , i)

            byte = posicao // 8

            bit = posicao % 8

            mascara = 1 << bit

            verificar = self.vetor[byte] & mascara

            if verificar == 0:
                return False
        return True



