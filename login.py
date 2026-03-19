import tkinter as tk
from tkinter import messagebox
from database import conectar
from produtos import abrir_sistema


def verificar_login(entry_user, entry_pass, janela_login):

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


def abrir_login():

    janela_login = tk.Tk()
    janela_login.title("Login do Sistema")
    janela_login.geometry("300x200")

    tk.Label(janela_login,text="Usuário").pack(pady=5)
    entry_user = tk.Entry(janela_login)
    entry_user.pack()

    tk.Label(janela_login,text="Senha").pack(pady=5)
    entry_pass = tk.Entry(janela_login, show="*")
    entry_pass.pack()

    tk.Button(
        janela_login,
        text="Entrar",
        command=lambda: verificar_login(entry_user, entry_pass, janela_login)
    ).pack(pady=10)

    janela_login.mainloop()


