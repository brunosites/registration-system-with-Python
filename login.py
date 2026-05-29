import sqlite3

conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()

nome_usuario = input("Name: ")
senha_usuario = input("Password: ")

cursor.execute(
    "SELECT * FROM usuarios WHERE nome = ? AND senha = ?",
    (nome_usuario, senha_usuario)
)

resultado = cursor.fetchone()

if resultado:
    print("Login successful!")
else:
    print("Name or passwor incorrect")

conn.close()
