# Questão 1 — Filtro de Bloom

Camada de verificação preliminar que classifica identificadores antes de
consultar a base principal, reduzindo o número de acessos ao banco.

Cada identificador consultado recebe uma de duas classificações:

- **DEFINITIVAMENTE_DESCONHECIDO** — não está no histórico, e a consulta ao
  banco é dispensada;
- **POSSIVELMENTE_CONHECIDO** — pode estar no histórico, e segue para a
  verificação definitiva no SQLite.

A estrutura nunca descarta um identificador que esteja de fato no histórico.
O caminho inverso é possível: um identificador desconhecido pode ser
encaminhado para verificação desnecessária, e a frequência desses alarmes
falsos é controlada pela configuração.

O filtro é implementado no projeto, sem biblioteca pronta. Os bits ficam em
um `bytearray`, oito por byte. As k posições de cada identificador saem de um
único hash BLAKE2b, dividido em dois inteiros combinados pela técnica de
duplo hash de Kirsch e Mitzenmacher.

## Requisitos

Python 3, apenas biblioteca padrão (`hashlib`, `math`, `sqlite3`,
`configparser`, `time`). Nenhuma instalação é necessária.

## Estrutura

| Arquivo | Conteúdo |
| --- | --- |
| `main.py` | Programa principal: carga, consultas e relatório |
| `bloom_filter.py` | Filtro de Bloom: dimensionamento, inserção e consulta |
| `database.py` | Conexão com o SQLite e criação da tabela |
| `configuracao.py` | Leitura do `config.ini` |
| `config.ini` | Parâmetros de execução |
| `historico.txt` | 2.000.000 de identificadores históricos |
| `consultas.txt` | 500.000 identificadores a consultar |
| `historico.db` | Banco gerado na execução |

## Configuração

Os parâmetros ficam em `config.ini`, e nenhum deles exige alteração do
código-fonte:

```ini
[bloom]
# numero fixo, ou "auto" para contar os registros do proprio historico
quantidade_esperada = auto

[arquivos]
historico = historico.txt
consultas = consultas.txt
banco = historico.db
```

`quantidade_esperada = auto` faz o programa contar as linhas do histórico
antes de dimensionar o filtro. Um número fixo também é aceito.

Os caminhos podem ser absolutos ou relativos; quando relativos, valem a
partir da pasta do projeto, de modo que o programa funciona a partir de
qualquer diretório de trabalho. Para processar outros conjuntos de dados,
basta apontar `historico` e `consultas` para os novos arquivos.

A taxa máxima desejada de alarmes falsos é informada no início da execução,
em porcentagem.

## Execução

```bash
python3 main.py
```

O programa pede a taxa desejada, carrega o histórico no filtro e no SQLite e
então oferece dois modos de consulta:

```
Taxa de falsos positivos (%): 1
Histórico carregado!

===== MENU DE CONSULTAS =====
1 - Consulta individual
2 - Consulta em lote
Escolha uma opção: 2
Exibir resultados? (s/n): n
```

A opção **1** consulta um identificador informado no teclado. A opção **2**
processa o arquivo de consultas inteiro, e a pergunta seguinte controla se
cada resultado é exibido: com 500.000 consultas, a impressão domina o tempo
de execução, então para medir desempenho convém responder `n`.

A tabela do banco é reconstruída a cada execução, o que explica o tempo de
carregamento. Os identificadores são tratados sem distinção entre maiúsculas
e minúsculas.

Para executar sem interação, as respostas podem ser enviadas pela entrada
padrão:

```bash
printf "1\n2\nn\n" | python3 main.py
```

## Entrada

Um identificador por linha, em ambos os arquivos:

```
USR-8F31A92C
USR-1B7D440E
USR-92AC110F
```

Os arquivos são lidos linha a linha, sem carregamento integral em memória,
inclusive na contagem automática de registros, feita em blocos de 1 MiB.

## Saída

Quando a exibição está ativada, cada identificador consultado produz:

```
USR-92AC110F
Classificação: POSSIVELMENTE_CONHECIDO
Verificação definitiva: ENCONTRADO

USR-00000001
Classificação: DEFINITIVAMENTE_DESCONHECIDO
Verificação definitiva: DISPENSADA

USR-FFFFFFFF
Classificação: POSSIVELMENTE_CONHECIDO
Verificação definitiva: NÃO_ENCONTRADO
```

O terceiro caso é um alarme falso: o filtro encaminhou para verificação um
identificador que não estava no histórico.

Ao final, o programa apresenta a configuração usada, o monitoramento das
consultas, os tempos de carregamento e de consulta e a memória ocupada pelo
vetor de bits:

```
MONITORAMENTO
Total de consultas: 500000
Consultas dispensadas: 247538
Verificações definitivas: 252462
alarmes falsos: 2462
taxa observada de alarmes falsos: 0.98%
```

A taxa observada é a quantidade de alarmes falsos dividida pelo total de
consultas com identificadores realmente desconhecidos.

## Avaliação experimental

Resultados com 2.000.000 de registros históricos e 500.000 consultas, das
quais 250.000 correspondem a identificadores presentes no histórico:

| Métrica | A — 5% | B — 1% | C — 0,1% |
| --- | --- | --- | --- |
| Memória do filtro | 1,486594 MiB | 2,285256 MiB | 3,427884 MiB |
| Quantidade de hashes | 4 | 7 | 10 |
| Consultas dispensadas | 237.556 | 247.538 | 249.743 |
| Verificações definitivas | 262.444 | 252.462 | 250.257 |
| Alarmes falsos | 12.444 | 2.462 | 257 |
| Taxa observada | 4,98% | 0,98% | 0,10% |

As contagens são determinísticas para um mesmo par de arquivos e uma mesma
taxa desejada. Os tempos variam entre execuções e dependem da exibição dos
resultados; os medidos para o relatório estão no PDF.

Reduzir a taxa desejada diminui os alarmes falsos e aumenta as consultas
dispensadas, ao custo de mais memória e mais posições calculadas por
identificador.

## Dados de teste

Os dois conjuntos usados na avaliação acompanham o repositório. Para usar
conjuntos inéditos, basta substituí-los ou apontar o `config.ini` para
outros arquivos no mesmo formato: um identificador único por linha.

## Relatório

`Questao 1 - Filtro de Bloom.pdf` traz a estratégia adotada, o
dimensionamento, a análise de complexidade, os resultados experimentais e a
discussão técnica.
