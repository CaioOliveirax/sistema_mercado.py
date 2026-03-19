import tkinter as tk
from tkinter import ttk, messagebox
from database import conectar


def cadastrar_produto(entry_nome, entry_qtd, entry_preco, tabela):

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

    listar_produtos(tabela)


def listar_produtos(tabela):

    for linha in tabela.get_children():
        tabela.delete(linha)

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")

    for row in cursor.fetchall():
        tabela.insert("", tk.END, values=row)

    conn.close()


def abrir_sistema():

    janela = tk.Tk()
    janela.title("Sistema de Controle de Estoque")
    janela.geometry("700x500")

    tk.Label(
        janela,
        text="Sistema de Controle de Estoque",
        font=("Arial",18)
    ).pack(pady=10)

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

    tabela = ttk.Treeview(
        janela,
        columns=("ID","Nome","Quantidade","Preço"),
        show="headings"
    )

    tabela.heading("ID",text="ID")
    tabela.heading("Nome",text="Nome")
    tabela.heading("Quantidade",text="Quantidade")
    tabela.heading("Preço",text="Preço")

    tabela.pack(pady=20)

    tk.Button(
        frame,
        text="Cadastrar",
        command=lambda: cadastrar_produto(entry_nome, entry_qtd, entry_preco, tabela)
    ).grid(row=3,column=0,columnspan=2,pady=5)

    listar_produtos(tabela)

    janela.mainloop()