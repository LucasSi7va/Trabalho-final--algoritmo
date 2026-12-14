# Tabela Realmente criada

import sqlite3


def conexao_ao_banco():
    conexao = sqlite3.connect("historico.db")
    cursor = conexao.cursor()

    cursor.execute(
        "CREATE TABLE IF NOT EXISTS registros ("
        "identificador TEXT PRIMARY KEY)"
    )

    with open("historico.txt" , "r" , encoding="utf-8" ) as arquivo:
        identificadores = (
            (linha.strip() ,) for linha in arquivo if linha.strip()
        )

        cursor.execute("DELETE FROM registros")
        cursor.executemany("INSERT OR IGNORE INTO registros VALUES (?)" ,
                           identificadores)

    conexao.commit()

    cursor.close()
    conexao.close()



def consultar(identificador):
    identificador_encontrado = True

    conexao = sqlite3.connect("historico.db")
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT identificador FROM registros where identificador = ?",
        (identificador,)
    )

    resultado = cursor.fetchone()

    if resultado is None:
        identificador_encontrado = False
        print("Verificação definitiva: NÃO_ENCONTRADO")
    else:
        print("Verificação definitiva: ENCONTRADO")

    conexao.close()
    return identificador_encontrado


