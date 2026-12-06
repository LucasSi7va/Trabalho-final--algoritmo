"""
Testes automatizados do sistema Conecta Brasil.

Cobre as três situações exigidas no enunciado:

    redes pequenas              -> TesteRedesPequenas
    redes desconectadas         -> TesteRedesDesconectadas
    conexões de mesmo custo     -> TesteCustosIguais

E ainda o carregamento do arquivo, a estrutura Union-Find, o histórico
de decisões e a execução completa do programa.

Execução, a partir desta pasta:

    python3 -m unittest -v
"""

import os
import random
import subprocess
import sys
import tempfile
import unittest

from carregamento import carregar_rede
from kruskal import kruskal
from relatorio import gerar_historico
from union_find import UnionFind


DIRETORIO_PROJETO = os.path.dirname(os.path.abspath(__file__))

# Rede de exemplo do enunciado: 7 municípios e 11 conexões.
EXEMPLO = [
    (1, 2, 8),
    (1, 3, 5),
    (2, 3, 9),
    (2, 4, 11),
    (3, 4, 7),
    (3, 5, 12),
    (4, 5, 6),
    (4, 6, 10),
    (5, 6, 4),
    (5, 7, 13),
    (6, 7, 3),
]


# Saída especificada na seção 6 do enunciado, para a rede de exemplo.
SAIDA_ESPERADA = """=== CONECTA BRASIL ===

Municípios analisados: 7
Conexões disponíveis: 11

Conexões selecionadas:

6 - 7 | Custo: 3
5 - 6 | Custo: 4
1 - 3 | Custo: 5
4 - 5 | Custo: 6
3 - 4 | Custo: 7
1 - 2 | Custo: 8

----------------------------

Total de conexões: 6
Custo total: 33

Custo de todas as conexões: 88
Economia obtida: 55
Economia percentual: 62,50%

Situação: REDE COMPLETAMENTE CONECTADA
"""


# --------------------------------------------------------------------------
# Auxiliares
# --------------------------------------------------------------------------

def municipios_de(n):
    return list(range(1, n + 1))


def normalizar(arestas):
    """Converte as conexões em um conjunto, ignorando o sentido da ligação."""
    return {(min(a, b), max(a, b), custo) for a, b, custo in arestas}


def alcancaveis(n, arestas, inicio=1):
    """Municípios alcançáveis a partir de um ponto, por busca em largura.

    Percorre o grafo sem usar a estrutura Union-Find, para que a verificação
    seja independente da implementação que está sendo testada.
    """
    vizinhos = {municipio: [] for municipio in municipios_de(n)}

    for origem, destino, _ in arestas:
        vizinhos[origem].append(destino)
        vizinhos[destino].append(origem)

    visitados = {inicio}
    fila = [inicio]

    while fila:
        atual = fila.pop()

        for vizinho in vizinhos[atual]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append(vizinho)

    return visitados


def prim(n, arestas):
    """Implementação de referência, independente do Kruskal.

    Devolve o custo mínimo de uma árvore geradora, ou None quando o grafo
    não é conexo. Serve apenas para conferir o resultado em redes pequenas.
    """
    INFINITO = float("inf")

    # Entre conexões repetidas vale a mais barata; laços são ignorados.
    peso = {}

    for origem, destino, custo in arestas:
        if origem == destino:
            continue

        par = (min(origem, destino), max(origem, destino))

        if custo < peso.get(par, INFINITO):
            peso[par] = custo

    menor_custo = {municipio: INFINITO for municipio in municipios_de(n)}
    menor_custo[1] = 0

    fora = set(municipios_de(n))
    total = 0

    while fora:
        atual = min(fora, key=lambda municipio: menor_custo[municipio])

        if menor_custo[atual] == INFINITO:
            return None

        total += menor_custo[atual]
        fora.remove(atual)

        for outro in fora:
            par = (min(atual, outro), max(atual, outro))

            if par in peso and peso[par] < menor_custo[outro]:
                menor_custo[outro] = peso[par]

    return total


def grafo_aleatorio(n, extras, custo_maximo, sorteio):
    """Gera uma rede conexa aleatória.

    Primeiro uma árvore aleatória, que garante a conectividade, depois
    conexões adicionais que podem repetir pares ou ligar um município a
    ele próprio.
    """
    arestas = []

    for destino in range(2, n + 1):
        origem = sorteio.randint(1, destino - 1)
        arestas.append((origem, destino, sorteio.randint(1, custo_maximo)))

    for _ in range(extras):
        arestas.append((
            sorteio.randint(1, n),
            sorteio.randint(1, n),
            sorteio.randint(1, custo_maximo),
        ))

    sorteio.shuffle(arestas)

    return arestas


def executar(pasta, consultas=""):
    """Roda o programa na pasta indicada, respondendo às consultas finais."""
    return subprocess.run(
        [sys.executable, os.path.join(DIRETORIO_PROJETO, "main.py")],
        cwd=pasta,
        input=consultas,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def conteudo_de(n, arestas):
    """Monta o texto de um arquivo no formato do enunciado."""
    linhas = [f"{n} {len(arestas)}"]

    for origem, destino, custo in arestas:
        linhas.append(f"{origem} {destino} {custo}")

    return "\n".join(linhas) + "\n"


class BaseConecta(unittest.TestCase):
    """Verificações reaproveitadas pelas demais classes."""

    def assertArvoreGeradora(self, n, selecionadas):
        self.assertEqual(
            len(selecionadas),
            n - 1,
            "uma árvore geradora de N municípios tem exatamente N-1 conexões",
        )

        # Com N-1 conexões ligando todos os municípios não existe ciclo:
        # qualquer ciclo exigiria pelo menos uma conexão a mais.
        self.assertEqual(
            alcancaveis(n, selecionadas),
            set(municipios_de(n)),
            "as conexões selecionadas não alcançam todos os municípios",
        )


# --------------------------------------------------------------------------
# 1. Redes pequenas
# --------------------------------------------------------------------------

class TesteRedesPequenas(BaseConecta):

    def test_exemplo_do_enunciado(self):
        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(7), list(EXEMPLO))

        self.assertTrue(conectada)
        self.assertEqual(custo, 33)
        self.assertArvoreGeradora(7, arvore)

        # Os onze custos do exemplo são distintos, portanto existe uma única
        # solução de custo mínimo e o conjunto pode ser comparado diretamente.
        esperado = {
            (6, 7, 3),
            (5, 6, 4),
            (1, 3, 5),
            (4, 5, 6),
            (3, 4, 7),
            (1, 2, 8),
        }

        self.assertEqual(normalizar(arvore), esperado)

    def test_municipio_unico(self):
        arvore, custo, conectada, _, _, uf = kruskal(municipios_de(1), [])

        self.assertTrue(conectada)
        self.assertEqual(custo, 0)
        self.assertEqual(arvore, [])
        self.assertEqual(uf.quantidade_grupos, 1)

    def test_dois_municipios(self):
        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(2), [(1, 2, 42)])

        self.assertTrue(conectada)
        self.assertEqual(custo, 42)
        self.assertEqual(normalizar(arvore), {(1, 2, 42)})

    def test_conexao_redundante_descartada(self):
        # Triângulo: a conexão mais cara fecharia um circuito.
        arestas = [(1, 2, 1), (2, 3, 2), (1, 3, 3)]

        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(3), arestas)

        self.assertTrue(conectada)
        self.assertEqual(custo, 3)
        self.assertArvoreGeradora(3, arvore)
        self.assertNotIn((1, 3, 3), normalizar(arvore))

    def test_laco_e_conexao_duplicada(self):
        arestas = [
            (1, 1, 1),    # município ligado a ele próprio
            (1, 2, 5),
            (1, 2, 5),    # conexão repetida
            (2, 3, 5),
            (3, 4, 5),
            (4, 1, 9),
        ]

        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(4), arestas)

        self.assertTrue(conectada)
        self.assertEqual(custo, 15)
        self.assertArvoreGeradora(4, arvore)

        for origem, destino, _ in arvore:
            self.assertNotEqual(origem, destino, "um laço foi selecionado")

    def test_rede_em_cadeia(self):
        # Só existe uma forma de conectar: todas as conexões são obrigatórias.
        arestas = [(i, i + 1, i * 2) for i in range(1, 6)]

        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(6), arestas)

        self.assertTrue(conectada)
        self.assertEqual(custo, sum(custo for _, _, custo in arestas))
        self.assertEqual(normalizar(arvore), normalizar(arestas))


# --------------------------------------------------------------------------
# 2. Redes desconectadas
# --------------------------------------------------------------------------

class TesteRedesDesconectadas(BaseConecta):

    def setUp(self):
        # Cinco municípios em três blocos: {1,2}, {3,4} e {5}.
        self.arestas = [(1, 2, 3), (3, 4, 2)]
        self.resultado = kruskal(municipios_de(5), list(self.arestas))

    def test_identifica_inviabilidade(self):
        arvore, custo, conectada, _, _, uf = self.resultado

        self.assertFalse(conectada)
        self.assertEqual(uf.quantidade_grupos, 3)
        self.assertEqual(len(arvore), 2)
        self.assertEqual(custo, 5)

    def test_relaciona_os_grupos_isolados(self):
        grupos = self.resultado[3]

        # As chaves do dicionário são os representantes escolhidos durante a
        # execução e podem mudar; só o conteúdo dos grupos é significativo.
        obtidos = {frozenset(grupo) for grupo in grupos.values()}

        esperados = {
            frozenset({1, 2}),
            frozenset({3, 4}),
            frozenset({5}),
        }

        self.assertEqual(obtidos, esperados)

    def test_rede_sem_nenhuma_conexao(self):
        arvore, custo, conectada, grupos, _, uf = kruskal(municipios_de(4), [])

        self.assertFalse(conectada)
        self.assertEqual(uf.quantidade_grupos, 4)
        self.assertEqual(arvore, [])
        self.assertEqual(custo, 0)
        self.assertEqual(len(grupos), 4)

    def test_consulta_de_conectividade(self):
        uf = self.resultado[5]

        self.assertTrue(uf.conectados(1, 2))
        self.assertTrue(uf.conectados(3, 4))
        self.assertFalse(uf.conectados(1, 3))
        self.assertFalse(uf.conectados(1, 5))
        self.assertFalse(uf.conectados(4, 5))

    def test_consulta_em_rede_conectada(self):
        uf = kruskal(municipios_de(7), list(EXEMPLO))[5]

        for municipio in municipios_de(7):
            self.assertTrue(uf.conectados(1, municipio))


# --------------------------------------------------------------------------
# 3. Conexões de mesmo custo
# --------------------------------------------------------------------------

class TesteCustosIguais(BaseConecta):


    def test_todos_os_custos_iguais(self):
        arestas = [(1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 1, 5)]

        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(4), arestas)

        self.assertTrue(conectada)
        self.assertEqual(custo, 15)
        self.assertArvoreGeradora(4, arvore)

    def test_empate_parcial(self):
        arestas = [
            (1, 2, 2),
            (2, 3, 2),
            (3, 4, 2),
            (4, 5, 7),
            (1, 5, 7),    # empata com a conexão anterior
            (1, 3, 9),
        ]

        arvore, custo, conectada, _, _, _ = kruskal(municipios_de(5), arestas)

        self.assertTrue(conectada)
        self.assertEqual(custo, 13)
        self.assertArvoreGeradora(5, arvore)

    def test_todas_as_combinacoes_empatadas_tem_o_mesmo_custo(self):
        # Grafo completo de quatro municípios, todas as conexões iguais:
        # qualquer árvore geradora custa o mesmo.
        arestas = [
            (1, 2, 4), (1, 3, 4), (1, 4, 4),
            (2, 3, 4), (2, 4, 4), (3, 4, 4),
        ]

        custo = kruskal(municipios_de(4), arestas)[1]

        self.assertEqual(custo, 12)
        self.assertEqual(custo, prim(4, arestas))

    def test_otimalidade_em_redes_aleatorias(self):
        """Compara o custo obtido com o de uma implementação independente.

        O intervalo estreito de custos faz com que surjam muitos empates.
        """
        sorteio = random.Random(20251205)

        for rodada in range(50):
            n = sorteio.randint(2, 20)
            arestas = grafo_aleatorio(n, extras=n, custo_maximo=5, sorteio=sorteio)

            arvore, custo, conectada, _, _, _ = kruskal(municipios_de(n), list(arestas))

            with self.subTest(rodada=rodada, municipios=n):
                self.assertTrue(conectada)
                self.assertArvoreGeradora(n, arvore)
                self.assertEqual(custo, prim(n, arestas))
                self.assertEqual(custo, sum(c for _, _, c in arvore))


# --------------------------------------------------------------------------
# 4. Carregamento do arquivo
# --------------------------------------------------------------------------

class TesteCarregamento(unittest.TestCase):

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)

    def arquivo_com(self, texto):
        caminho = os.path.join(self.pasta.name, "rede.txt")

        with open(caminho, "w", encoding="utf-8") as arquivo:
            arquivo.write(texto)

        return caminho

    def test_carrega_o_exemplo(self):
        municipios, arestas = carregar_rede(self.arquivo_com(conteudo_de(7, EXEMPLO)))

        self.assertEqual(municipios, municipios_de(7))
        self.assertEqual(len(arestas), 11)
        self.assertEqual(arestas[0], (1, 2, 8))
        self.assertEqual(arestas[-1], (6, 7, 3))

    def test_recusa_custo_zero(self):
        with self.assertRaises(ValueError):
            carregar_rede(self.arquivo_com("2 1\n1 2 0\n"))

    def test_recusa_custo_negativo(self):
        with self.assertRaises(ValueError):
            carregar_rede(self.arquivo_com("2 1\n1 2 -5\n"))

    def test_recusa_municipio_fora_do_intervalo(self):
        with self.assertRaises(ValueError):
            carregar_rede(self.arquivo_com("2 1\n1 3 5\n"))

    def test_recusa_quantidade_de_municipios_invalida(self):
        with self.assertRaises(ValueError):
            carregar_rede(self.arquivo_com("0 0\n"))

    def test_recusa_linhas_sobrando(self):
        with self.assertRaises(ValueError):
            carregar_rede(self.arquivo_com("2 1\n1 2 5\n1 2 7\n"))

    def test_recusa_linhas_faltando(self):
        with self.assertRaises(ValueError):
            carregar_rede(self.arquivo_com("3 3\n1 2 5\n"))


# --------------------------------------------------------------------------
# 5. Estrutura de conjuntos disjuntos
# --------------------------------------------------------------------------

class TesteUnionFind(unittest.TestCase):

    def test_cada_municipio_comeca_isolado(self):
        uf = UnionFind(municipios_de(5))

        self.assertEqual(uf.quantidade_grupos, 5)

        for municipio in municipios_de(5):
            self.assertEqual(uf.find(municipio), municipio)

    def test_union_une_e_devolve_verdadeiro(self):
        uf = UnionFind(municipios_de(3))

        self.assertTrue(uf.union(1, 2))
        self.assertTrue(uf.conectados(1, 2))
        self.assertEqual(uf.quantidade_grupos, 2)

    def test_union_recusa_municipios_do_mesmo_grupo(self):
        uf = UnionFind(municipios_de(3))
        uf.union(1, 2)

        self.assertFalse(uf.union(1, 2))
        self.assertFalse(uf.union(2, 1))
        self.assertEqual(uf.quantidade_grupos, 2)

    def test_conectividade_e_transitiva(self):
        uf = UnionFind(municipios_de(4))
        uf.union(1, 2)
        uf.union(3, 4)

        self.assertFalse(uf.conectados(1, 4))

        uf.union(2, 3)

        self.assertTrue(uf.conectados(1, 4))
        self.assertEqual(uf.quantidade_grupos, 1)

    def test_compressao_de_caminho(self):
        """Depois de uma identificação, o caminho percorrido fica achatado.

        A cadeia é montada diretamente porque a união por tamanho, usada
        pela operação de consolidação, nunca produziria uma tão profunda.
        """
        uf = UnionFind(municipios_de(4))

        uf.pai[1] = 2
        uf.pai[2] = 3
        uf.pai[3] = 4

        self.assertEqual(uf.find(1), 4)

        self.assertEqual(uf.pai[1], 4)
        self.assertEqual(uf.pai[2], 4)
        self.assertEqual(uf.pai[3], 4)

    def test_uniao_por_tamanho(self):
        uf = UnionFind(municipios_de(6))

        # Grupo com quatro municípios.
        uf.union(1, 2)
        uf.union(1, 3)
        uf.union(1, 4)

        # Grupo com dois municípios.
        uf.union(5, 6)

        raiz_maior = uf.find(1)
        raiz_menor = uf.find(5)

        uf.union(5, 1)

        # O grupo menor passa a apontar para o maior, e não o contrário.
        self.assertEqual(uf.pai[raiz_menor], raiz_maior)
        self.assertEqual(uf.find(5), raiz_maior)

    def test_profundidade_permanece_pequena(self):
        """Mesmo após milhares de consolidações a estrutura não fica profunda."""
        total = 10000
        uf = UnionFind(municipios_de(total))

        for municipio in range(2, total + 1):
            uf.union(1, municipio)

        for municipio in municipios_de(total):
            saltos = 0
            atual = municipio

            while uf.pai[atual] != atual:
                atual = uf.pai[atual]
                saltos += 1

            self.assertLessEqual(saltos, 3)

    def test_obter_grupo_e_obter_todos_grupos(self):
        uf = UnionFind(municipios_de(5))
        uf.union(1, 2)
        uf.union(3, 4)

        self.assertEqual(sorted(uf.obter_grupo(1)), [1, 2])

        grupos = uf.obter_todos_grupos()
        obtidos = {frozenset(grupo) for grupo in grupos.values()}

        self.assertEqual(
            obtidos,
            {frozenset({1, 2}), frozenset({3, 4}), frozenset({5})},
        )


# --------------------------------------------------------------------------
# 6. Histórico das decisões
# --------------------------------------------------------------------------

class TesteHistorico(unittest.TestCase):

    def setUp(self):
        self.resultado = kruskal(municipios_de(7), list(EXEMPLO))

    def test_um_registro_por_conexao_selecionada(self):
        arvore = self.resultado[0]
        historico = self.resultado[4]

        self.assertEqual(len(historico), len(arvore))

        for registro, (origem, destino, custo) in zip(historico, arvore):
            self.assertEqual(registro["origem"], origem)
            self.assertEqual(registro["destino"], destino)
            self.assertEqual(registro["custo"], custo)

    def test_grupos_restantes_diminuem_ate_um(self):
        historico = self.resultado[4]
        restantes = [registro["grupos_restantes"] for registro in historico]

        self.assertEqual(restantes, [6, 5, 4, 3, 2, 1])

    def test_grava_o_arquivo_de_historico(self):
        historico = self.resultado[4]

        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)

        anterior = os.getcwd()
        self.addCleanup(os.chdir, anterior)

        # gerar_historico grava em "historico.txt" na pasta atual.
        os.chdir(pasta.name)
        gerar_historico(historico)

        with open("historico.txt", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()

        self.assertEqual(conteudo.count("Conexão:"), len(historico))
        self.assertEqual(conteudo.count("Custo:"), len(historico))
        self.assertEqual(conteudo.count("Grupos independentes restantes:"), len(historico))
        self.assertIn("Grupos independentes restantes: 1", conteudo)


# --------------------------------------------------------------------------
# 7. Execução completa do programa
# --------------------------------------------------------------------------

class TesteExecucaoCompleta(unittest.TestCase):

    def escrever(self, pasta, n, arestas):
        caminho = os.path.join(pasta, "rede.txt")

        with open(caminho, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo_de(n, arestas))

    def test_programa_processa_o_exemplo(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)

        self.escrever(pasta.name, 7, EXEMPLO)

        execucao = executar(pasta.name)

        self.assertEqual(execucao.returncode, 0, execucao.stderr)

        # A saída precisa reproduzir o formato da seção 6 do enunciado.
        obtido = "\n".join(execucao.stdout.split("\n")[:24]) + "\n"

        self.assertEqual(obtido, SAIDA_ESPERADA)
        self.assertTrue(os.path.exists(os.path.join(pasta.name, "historico.txt")))

    def test_consulta_de_conectividade_pelo_programa(self):
        """RF10: o usuário informa os municípios e o programa responde."""
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)

        # Cinco municípios em três blocos isolados.
        self.escrever(pasta.name, 5, [(1, 2, 3), (3, 4, 2)])

        execucao = executar(pasta.name, consultas="1 2\n1 5\n3 4\n")

        self.assertEqual(execucao.returncode, 0, execucao.stderr)
        self.assertIn("Situação: PROJETO INVIÁVEL", execucao.stdout)
        self.assertIn("1 e 2: CONECTADOS", execucao.stdout)
        self.assertIn("1 e 5: NÃO CONECTADOS", execucao.stdout)
        self.assertIn("3 e 4: CONECTADOS", execucao.stdout)

    def test_recusa_consulta_invalida(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)

        self.escrever(pasta.name, 7, EXEMPLO)

        execucao = executar(pasta.name, consultas="1 99\n1\nabc def\n")

        self.assertEqual(execucao.returncode, 0, execucao.stderr)
        self.assertIn("devem estar entre 1 e 7", execucao.stdout)
        self.assertIn("exatamente dois municípios", execucao.stdout)
        self.assertIn("devem ser números inteiros", execucao.stdout)


# --------------------------------------------------------------------------
# 8. Escala
# --------------------------------------------------------------------------

class TesteEscala(unittest.TestCase):

    def test_rede_longa_nao_estoura_a_pilha(self):
        """Cadeia de 50.000 municípios.

        Sem a união por tamanho a identificação recursiva ultrapassaria o
        limite de recursão do interpretador.
        """
        total = 50000
        arestas = [(i, i + 1, i) for i in range(1, total)]

        arvore, _, conectada, _, _, _ = kruskal(municipios_de(total), arestas)

        self.assertTrue(conectada)
        self.assertEqual(len(arvore), total - 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)