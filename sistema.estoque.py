import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ==========================
# BANCO DE DADOS
# ==========================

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
        cursor.execute("INSERT INTO usuarios (usuario,senha) VALUES ('admin','123')")

    conn.commit()
    conn.close()

# ==========================
# LOGIN
# ==========================

def verificar_login():

    usuario = entry_user.get()
    senha = entry_pass.get()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario=? AND senha=?",
        (usuario, senha)
    )

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        janela_login.destroy()
        abrir_sistema()

    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos")

# ==========================
# PRODUTOS
# ==========================

def cadastrar_produto():

    nome = entry_nome.get()
    qtd = entry_qtd.get()
    preco = entry_preco.get()

    if not qtd.isdigit():
        messagebox.showerror("Erro","Quantidade deve ser número")
        return

    try:
        preco = float(preco)
    except:
        messagebox.showerror("Erro","Preço inválido")
        return

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO produtos (nome,quantidade,preco) VALUES (?,?,?)",
        (nome, int(qtd), preco)
    )

    conn.commit()
    conn.close()

    listar_produtos()
    limpar_campos()

def listar_produtos():

    for linha in tabela.get_children():
        tabela.delete(linha)

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")

    for row in cursor.fetchall():
        tabela.insert("", tk.END, values=row)

    conn.close()

def entrada_produto():

    selecionado = tabela.focus()

    if not selecionado:
        return

    dados = tabela.item(selecionado)

    id_prod = dados["values"][0]

    qtd = entry_mov.get()

    if not qtd.isdigit():
        return

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE produtos SET quantidade = quantidade + ? WHERE id=?",
        (qtd, id_prod)
    )

    conn.commit()
    conn.close()

    listar_produtos()

def saida_produto():

    selecionado = tabela.focus()

    if not selecionado:
        return

    dados = tabela.item(selecionado)

    id_prod = dados["values"][0]

    qtd = entry_mov.get()

    if not qtd.isdigit():
        return

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE produtos SET quantidade = quantidade - ? WHERE id=?",
        (qtd, id_prod)
    )

    conn.commit()
    conn.close()

    listar_produtos()

def limpar_campos():

    entry_nome.delete(0, tk.END)
    entry_qtd.delete(0, tk.END)
    entry_preco.delete(0, tk.END)

# ==========================
# INTERFACE SISTEMA
# ==========================

def abrir_sistema():

    global entry_nome, entry_qtd, entry_preco
    global entry_mov, tabela

    janela = tk.Tk()
    janela.title("Sistema de Controle de Estoque")
    janela.geometry("700x500")

    titulo = tk.Label(janela,text="Sistema de Controle de Estoque",font=("Arial",18))
    titulo.pack(pady=10)

    frame = tk.Frame(janela)
    frame.pack()

    tk.Label(frame,text="Produto").grid(row=0,column=0)
    entry_nome = tk.Entry(frame)
    entry_nome.grid(row=0,column=1)

    tk.Label(frame,text="Quantidade").grid(row=1,column=0)
    entry_qtd = tk.Entry(frame)
    entry_qtd.grid(row=1,column=1)

    tk.Label(frame,text="Preço").grid(row=2,column=0)
    entry_preco = tk.Entry(frame)
    entry_preco.grid(row=2,column=1)

    tk.Button(frame,text="Cadastrar",command=cadastrar_produto).grid(row=3,column=0,columnspan=2,pady=5)

    tabela = ttk.Treeview(janela,columns=("ID","Nome","Quantidade","Preço"),show="headings")

    tabela.heading("ID",text="ID")
    tabela.heading("Nome",text="Nome")
    tabela.heading("Quantidade",text="Quantidade")
    tabela.heading("Preço",text="Preço")

    tabela.pack(pady=20)

    frame_mov = tk.Frame(janela)
    frame_mov.pack()

    tk.Label(frame_mov,text="Quantidade").grid(row=0,column=0)

    entry_mov = tk.Entry(frame_mov)
    entry_mov.grid(row=0,column=1)

    tk.Button(frame_mov,text="Entrada",command=entrada_produto).grid(row=1,column=0,pady=5)
    tk.Button(frame_mov,text="Saída",command=saida_produto).grid(row=1,column=1,pady=5)

    listar_produtos()

    janela.mainloop()

# ==========================
# INTERFACE LOGIN
# ==========================

criar_banco()

janela_login = tk.Tk()
janela_login.title("Login do Sistema")
janela_login.geometry("400x200")

tk.Label(janela_login,text="Usuário").pack(pady=5)
entry_user = tk.Entry(janela_login)
entry_user.pack()

tk.Label(janela_login,text="Senha").pack(pady=5)
entry_pass = tk.Entry(janela_login,show="*")
entry_pass.pack()

tk.Button(janela_login,text="Entrar",command=verificar_login).pack(pady=10)

janela_login.mainloop()