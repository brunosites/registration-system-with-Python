import hashlib
import sqlite3

conn = sqlite3.connect("usuarios.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
   id INTEGER PRIMARY KEY AUTOINCREMENT,
   nome TEXT NOT NULL,
   senha TEXT NOT NULL
)
""")

nome_usuario = input("name: ")
senha_usuario = input("password: ")


cursor.execute(
    "INSERT INTO usuarios (nome, senha) VALUES (?, ?)",
    (nome_usuario, senha_usuario)
)

# cursor.execute("DELETE FROM usuarios WHERE nome = ?", ("User example"))

conn.commit()

conn.close()