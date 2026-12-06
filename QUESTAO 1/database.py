import sqlite3

from configuracao import carregar

arquivos = carregar()

conexao = sqlite3.connect(arquivos["banco"])

cursor = conexao.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS registros (
identificador TEXT PRIMARY KEY 
)
""")

conexao.commit()