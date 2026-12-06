# Questão 2 — Conecta Brasil

Sistema que determina quais conexões de fibra óptica devem ser construídas
para interligar um conjunto de municípios com o menor investimento total
possível, identificando também quando a interligação completa é inviável.

A seleção das conexões usa o algoritmo de Kruskal sobre uma estrutura de
conjuntos disjuntos (Union-Find) implementada no projeto, com compressão de
caminho e união por tamanho.

## Requisitos

Python 3, sem bibliotecas externas. Nenhuma instalação é necessária.

## Estrutura

| Arquivo | Conteúdo |
| --- | --- |
| `main.py` | Programa principal: lê a rede, processa e exibe o relatório |
| `carregamento.py` | Leitura e validação do arquivo de entrada |
| `kruskal.py` | Seleção das conexões de menor custo |
| `union_find.py` | Estrutura de conjuntos disjuntos |
| `relatorio.py` | Geração do `historico.txt` |
| `gerador.py` | Geração dos conjuntos de dados de teste |
| `test_conecta_brasil.py` | Testes automatizados |
| `rede.txt` | Rede de exemplo do enunciado |
| `dados/` | Conjuntos usados na avaliação experimental |

## Execução

O programa lê o arquivo `rede.txt` da pasta atual:

```bash
python3 main.py
```

Para processar outro conjunto, copie-o sobre o `rede.txt`:

```bash
cp dados/rede_b.txt rede.txt && python3 main.py
```

### Entrada

A primeira linha traz a quantidade de municípios e de conexões. As demais
trazem origem, destino e custo de implantação:

```
7 11
1 2 8
1 3 5
...
```

Os municípios são numerados de 1 até N e os custos são inteiros positivos.
Conexões repetidas e ligações de um município com ele próprio são aceitas
na entrada e descartadas durante a seleção.

### Saída

No terminal, as conexões selecionadas, o custo total, a economia em relação
à construção de todas as conexões disponíveis e a situação da rede. Quando a
interligação completa é impossível, o programa informa que o projeto é
inviável e relaciona os grupos que permaneceriam isolados.

Em disco, o arquivo `historico.txt`, com cada conexão selecionada, seu custo
e a quantidade de grupos independentes restantes após a inclusão.

### Consulta de conectividade

Depois do relatório, o programa permite consultar se dois municípios estão
conectados, considerando exclusivamente as conexões selecionadas para
implantação. Informe os dois números separados por espaço, um par por linha,
e encerre com ENTER:

```
=== CONSULTA DE CONECTIVIDADE ===

Informe dois municípios separados por espaço. ENTER encerra.
> 1 7
1 e 7: CONECTADOS
> 
```

## Geração dos dados de teste

```bash
python3 gerador.py              # cenários A, B e C em dados/
python3 gerador.py --desconectada   # rede propositalmente inviável
python3 gerador.py --tudo           # todos os arquivos acima
```

Uma rede avulsa, com tamanho e semente à escolha:

```bash
python3 gerador.py --n 800 --m 4000 --saida dados/rede_nova.txt
```

Cada rede conexa é construída em duas etapas: primeiro uma árvore aleatória,
que garante a conectividade, depois as conexões restantes, sorteadas sem
repetir pares e sem ligar um município a ele próprio. A lista final é
embaralhada.

A semente padrão de cada rede é a quantidade de municípios somada a 2026
(constante `DESLOCAMENTO_SEMENTE`). Por isso o gerador recria os arquivos de
`dados/` byte a byte, e os resultados da avaliação experimental podem ser
reproduzidos integralmente.

### Conjuntos disponíveis

| Arquivo | Municípios | Conexões | Semente |
| --- | --- | --- | --- |
| `dados/rede_a.txt` | 100 | 500 | 2126 |
| `dados/rede_b.txt` | 5.000 | 25.000 | 7026 |
| `dados/rede_c.txt` | 50.000 | 250.000 | 52026 |
| `dados/rede_desconectada.txt` | 1.000 | 1.494 | 3026 |

A rede desconectada é formada por três blocos de 400, 300 e 300 municípios,
sem nenhuma ligação entre si, e serve para verificar a identificação da
inviabilidade.

## Testes automatizados

```bash
python3 -m unittest -v
```

São 37 testes, organizados nas situações exigidas pelo enunciado:

| Classe | Verifica |
| --- | --- |
| `TesteRedesPequenas` | Exemplo do enunciado, rede mínima, descarte de circuitos, laços e conexões repetidas |
| `TesteRedesDesconectadas` | Identificação da inviabilidade, grupos isolados e consultas de conectividade |
| `TesteCustosIguais` | Redes com conexões de mesmo custo, incluindo 50 redes aleatórias conferidas contra uma implementação independente do algoritmo de Prim |
| `TesteCarregamento` | Recusa de custos não positivos, municípios fora do intervalo e arquivos malformados |
| `TesteUnionFind` | Operações de identificação e consolidação, compressão de caminho e união por tamanho |
| `TesteHistorico` | Registro das decisões e gravação do `historico.txt` |
| `TesteExecucaoCompleta` | Execução do programa de ponta a ponta, conferindo a saída contra o formato da seção 6 do enunciado e as consultas de conectividade |
| `TesteEscala` | Rede de 50.000 municípios em cadeia |

Nas redes com custos repetidos existe mais de uma solução ótima, por isso os
testes verificam o custo total e as propriedades da árvore resultante, nunca
um conjunto específico de conexões.

## Relatório

`Questao 2 - Conecta Brasil.pdf` traz a modelagem do problema, a estratégia
de seleção, o gerenciamento da conectividade, as otimizações aplicadas, a
análise de complexidade, os resultados experimentais e as limitações da
solução.
