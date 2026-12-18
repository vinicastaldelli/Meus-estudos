import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox


class Livro:
    def __init__(self, titulo, preco, id=None):
        if titulo == "":
            raise ValueError("título vazio")
        if preco <= 0:
            raise ValueError("preço precisa ser maior que zero")
        self.id = id
        self.titulo = titulo
        self.preco = preco

    @classmethod
    def from_row(cls, linha):
        id, titulo, preco = linha
        return cls(titulo, preco, id)

    def to_params(self):
        return (self.titulo, self.preco)

    def __str__(self):
        return f"{self.titulo}: R$ {self.preco:.2f}"


class RepositorioLivros:
    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS livros (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    titulo TEXT NOT NULL,
                    preco REAL NOT NULL
                )
            """)

    def salvar(self, livro):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO livros (titulo, preco) VALUES (?, ?)",
                livro.to_params(),
            )
            livro.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, titulo, preco FROM livros ORDER BY titulo"
            ).fetchall()
        return [Livro.from_row(linha) for linha in linhas]

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM livros WHERE id = ?", (id,))


class Biblioteca(tk.Tk):
    def __init__(self, repo):
        super().__init__()
        self.title("Biblioteca")
        self.repo = repo
        self.livros = []

        self.campo_titulo = tk.Entry(self, width=25)
        self.campo_titulo.grid(row=0, column=0, padx=8, pady=4)
        self.campo_preco = tk.Entry(self, width=10)
        self.campo_preco.grid(row=0, column=1, padx=8, pady=4)
        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=0, column=2, padx=8, pady=4)
        self.lista = tk.Listbox(self, width=45, height=6)
        self.lista.grid(row=1, column=0, columnspan=3, padx=8, pady=8)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=2, column=0, columnspan=3, pady=4)
        self.atualizar_lista()

    def atualizar_lista(self):
        self.lista.delete(0, tk.END)
        for livro in self.livros:
            self.lista.insert(tk.END, str(livro))

    def adicionar(self):
        try:
            livro = Livro(self.campo_titulo.get().strip(), self.campo_preco.get())
        except ValueError:
            return
        self.repo.salvar(livro)
        self.campo_titulo.delete(0, tk.END)
        self.campo_preco.delete(0, tk.END)
        self.atualizar_lista()

    def excluir(self):
        selecao = self.lista.curselection()
        if not selecao:
            return
        livro = self.livros[selecao[0]]
        if not messagebox.askyesno("Excluir", f"Excluir {livro.titulo}?"):
            return
        self.repo.remover(selecao[0])
        self.atualizar_lista()


repo = RepositorioLivros(Path(__file__).parent / "biblioteca.db")
app = Biblioteca(repo)
app.mainloop()