import sqlite3

def conectar():
    return sqlite3.connect("estoque.db")

def criar_banco():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT,
    senha TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    quantidade INTEGER,
    preco REAL
    )
    """)

    cursor.execute("SELECT * FROM usuarios WHERE usuario='admin'")

    if cursor.fetchone() is None:
        cursor.execute(
            "INSERT INTO usuarios (usuario, senha) VALUES ('admin','123')"
        )

    conn.commit()
    conn.close()