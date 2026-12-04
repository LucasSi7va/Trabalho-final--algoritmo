import sqlite3

conexao = sqlite3.connect("historico.db")

cursor = conexao.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS registros (
identificador TEXT PRIMARY KEY 
)
""")

conexao.commit()