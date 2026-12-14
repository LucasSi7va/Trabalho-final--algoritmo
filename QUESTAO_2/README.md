# Questão 2 — Conecta Brasil

Projeto de Bloco — Ciência da Computação

## Objetivo

Selecionar conexões de fibra óptica com menor custo total, evitando ciclos e identificando redes inviáveis. A solução utiliza Kruskal e uma estrutura Union-Find própria, com compressão de caminhos e união por tamanho.

## Requisitos e arquivos

Python 3, sem bibliotecas externas. São utilizadas as bibliotecas padrão `random` e `unittest` para geração e testes.

| Arquivo | Função |
|---|---|
| `main.py` | Leitura da rede, relatório financeiro, histórico e consulta de conectividade. |
| `kruskal.py` | Ordenação e seleção das conexões. |
| `union_find.py` | Operações `find` e `union` e contador de grupos. |
| `gerador_dados.py` | Geração dos três cenários experimentais. |
| `test_kruskal.py` | Três testes automatizados obrigatórios. |
| `rede.txt` | Entrada utilizada pelo programa principal. |
| `historico.txt` | Saída gerada com as decisões, sobrescrita a cada execução. |
| `Relatorio_Questao_2_Conecta_Brasil.pdf` | Relatório técnico. |

## Geração dos dados

Na pasta da questão, execute:

```bash
python3 gerador_dados.py
```

O gerador utiliza `random.seed(42)`, custos inteiros entre 1 e 1.000 e uma cadeia inicial de N−1 conexões para garantir conectividade. As conexões adicionais são aleatórias, sem laços, podendo existir duplicatas. São produzidos:

| Arquivo | Municípios | Conexões |
|---|---:|---:|
| `rede_pequena.txt` | 100 | 500 |
| `rede_regional.txt` | 5.000 | 25.000 |
| `rede_nacional.txt` | 50.000 | 250.000 |

A primeira linha contém `N M`; cada linha seguinte contém `A B C` (origem, destino, custo).

## Execução

O `main.py` lê `rede.txt`. Copie o cenário desejado para esse nome antes de executar (os comandos abaixo sobrescrevem `rede.txt`):

```bash
cp rede_pequena.txt rede.txt
python3 main.py
```

Para os demais cenários, repita com `rede_regional.txt` e `rede_nacional.txt`. Ao final, informe dois municípios válidos para consultar se estão conectados. O relatório financeiro aparece para redes viáveis; redes inviáveis apresentam os grupos isolados. O histórico registra cada conexão aceita, seu custo e a quantidade de grupos restantes.

## Testes automatizados

```bash
python3 -m unittest test_kruskal -v
```

| Teste | Custo esperado | Conexões selecionadas | Grupos finais |
|---|---:|---:|---:|
| Rede pequena | 9 | 3 | 1 |
| Rede desconectada | 9 (parcial) | 3 | 2 |
| Conexões de mesmo custo | 15 | 3 | 1 |

Resultado registrado no PyCharm: `Ran 3 tests in 0.002s` / `OK`. Os testes não dependem do arquivo `rede.txt`.

## Resultados experimentais

| Métrica | Pequena | Regional | Nacional |
|---|---:|---:|---:|
| Municípios | 100 | 5.000 | 50.000 |
| Conexões disponíveis | 500 | 25.000 | 250.000 |
| Conexões selecionadas | 99 | 4.999 | 49.999 |
| Custo total | 11.631 | 600.105 | 5.913.772 |
| Custo de todas as conexões | 244.645 | 12.544.101 | 124.982.789 |
| Economia | 233.014 | 11.943.996 | 119.069.017 |
| Economia percentual | 95,25% | 95,22% | 95,27% |
| Situação | Conectada | Conectada | Conectada |

Os valores foram registrados nas capturas das execuções. Não foram fornecidas medições de tempo ou memória da Questão 2.

## Complexidade

A ordenação das M conexões custa O(M log M). Com compressão de caminhos e união por tamanho, as operações Union-Find custam O(α(N)) amortizado. O processamento do Kruskal custa O(N + M log M + M α(N)); o espaço total é O(N + M), incluindo as arestas, o histórico e o Union-Find. A rede desconectada resulta em uma floresta geradora mínima, não em uma árvore que conecta todos os municípios.
