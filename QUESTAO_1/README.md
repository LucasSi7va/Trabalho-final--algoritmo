# Questão 1 — Sentinela Cybersecurity

Projeto de Bloco — Ciência da Computação

## Objetivo

Reduzir consultas desnecessárias ao SQLite por meio de um Filtro de Bloom implementado em Python. A estrutura classifica identificadores como `DEFINITIVAMENTE_DESCONHECIDO` ou `POSSIVELMENTE_CONHECIDO`. Apenas o segundo caso exige verificação definitiva no banco.

## Requisitos e arquivos

- Python 3 (bibliotecas padrão, incluindo `sqlite3`, `hashlib`, `math` e `time`).
- `main.py`: carregamento, consultas em lote e relatório experimental.
- `bloom_filter.py`: implementação da estrutura probabilística.
- `database.py`: carregamento e consulta ao SQLite.
- `validacao.py`: teste separado de ausência de falsos negativos, se mantido na versão final.
- `historico.txt`: 2.000.000 de identificadores únicos.
- `consultas.txt`: 500.000 identificadores para consulta.
- `Questao_1_Filtro_de_Bloom_Atualizado.pdf`: relatório técnico já elaborado.

## Execução

Na pasta da questão, coloque os dois arquivos TXT ao lado do `main.py` e execute:

```bash
python3 main.py
```

Informe a taxa desejada de alarmes falsos. Na versão com contagem automática, a quantidade esperada é obtida do histórico; se a versão entregue solicitar esse valor, informe `2000000`. Para os experimentos, execute três vezes, informando `5`, `1` e `0.1` (com ponto decimal). Utilize os mesmos arquivos em todas as execuções.

O SQLite deve carregar o mesmo histórico utilizado pelo Bloom. O arquivo de banco de dados é criado pelo programa. A saída apresenta a classificação de cada identificador e as sete métricas experimentais.

## Dados de teste

Os identificadores seguem o formato `USR-8F31A92C` (oito dígitos hexadecimais após o prefixo). O conjunto usado nos experimentos contém 100.000 consultas a identificadores conhecidos e 400.000 a desconhecidos. Para reproduzir os resultados, preserve os arquivos originais. Caso seja utilizado um script gerador, inclua-o no repositório e documente seu comando de execução; o nome e o código desse script da Questão 1 não foram confirmados na versão recebida.

## Resultados experimentais

| Métrica | A — 5% | B — 1% | C — 0,1% |
|---|---:|---:|---:|
| Memória do vetor (MiB) | 1,486594 | 2,285256 | 3,427884 |
| Tempo de processamento do histórico (s) | 8,0070 | 13,5852 | 19,9777 |
| Tempo das consultas (s) | 13,0367 | 12,2341 | 12,8148 |
| Consultas dispensadas | 379.671 | 395.996 | 399.590 |
| Verificações definitivas | 120.329 | 104.004 | 100.410 |
| Alarmes falsos | 20.329 | 4.004 | 410 |
| Taxa observada | 5,0823% | 1,0010% | 0,1025% |

A memória aumenta à medida que a taxa desejada diminui, enquanto os alarmes falsos e as verificações definitivas diminuem. Os tempos são resultados das execuções apresentadas, não garantias de desempenho em outros ambientes.

## Validação

A operação de consulta deve retornar verdadeiro para todos os identificadores inseridos. A função `validar_falsos_negativos(filtro)` pode verificar o histórico completo fora do cronômetro experimental. A taxa observada é `FP / (FP + VN)`; a quantidade de consultas dispensadas equivale a VN quando não há falsos negativos e o banco está sincronizado. Não há resultado de uma nova validação exaustiva nas capturas experimentais fornecidas.
