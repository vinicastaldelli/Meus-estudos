"""Brechó: cadastro de roupas com banco SQLite e janela Tkinter."""
import sqlite3
import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

if getattr(sys, "frozen", False):          # True só quando roda como executável
    PASTA = Path(sys.executable).parent    # a pasta onde está o .exe
else:
    PASTA = Path(__file__).parent          # a pasta do .py, como sempre

BANCO = PASTA / "brecho.db"


class Roupa:
    """Uma roupa à venda no brechó."""

    def __init__(self, descricao, preco, id=None):
        """Cria a roupa.

        Recebe: a descrição (um texto), o preço (um número) e o id do banco.
        Erro: ValueError se a descrição vier vazia ou o preço não for maior que zero.
        """
        if descricao == "":
            raise ValueError("a descrição não pode ficar vazia")
        if preco <= 0:
            raise ValueError("o preço tem que ser maior que zero")
        self.id = id
        self.descricao = descricao
        self.preco = preco

    @classmethod
    def from_row(cls, linha):
        """Retorna a Roupa montada com uma linha do banco (id, descricao, preco)."""
        id, descricao, preco = linha
        return cls(descricao, preco, id)

    def to_params(self):
        """Retorna a tupla (descricao, preco), na ordem dos ? do INSERT."""
        return (self.descricao, self.preco)

    def __str__(self):
        """Retorna o texto da lista, como Jaqueta jeans: R$ 54.00."""
        return f"{self.descricao}: R$ {self.preco:.2f}"


class RepositorioRoupas:
    """Guarda as roupas na tabela roupas do banco. Só esta classe sabe SQL."""

    def __init__(self, caminho):
        """Guarda o caminho do banco e cria a tabela, se ainda não existir."""
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS roupas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    descricao TEXT NOT NULL,
                    preco REAL NOT NULL
                )
            """)

    def salvar(self, roupa):
        """Grava uma roupa nova.

        Recebe: um objeto Roupa.
        Depois de salvar, o roupa.id passa a ter o id gerado pelo banco.
        """
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO roupas (descricao, preco) VALUES (?, ?)",
                roupa.to_params(),
            )
            roupa.id = cursor.lastrowid

    def listar(self):
        """Retorna a lista de objetos Roupa, em ordem de descrição."""
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, descricao, preco FROM roupas ORDER BY descricao"
            ).fetchall()
        return [Roupa.from_row(linha) for linha in linhas]

    def atualizar(self, roupa):
        """Troca a descrição e o preço da roupa que tem o id de roupa.id.

        Recebe: um objeto Roupa com o id da roupa que já está no banco.
        """
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "UPDATE roupas SET descricao = ?, preco = ? WHERE id = ?",
                (roupa.descricao, roupa.preco, roupa.id),
            )

    def remover(self, id):
        """Apaga a roupa com este id.

        Recebe: o id (um número), não o objeto.
        """
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM roupas WHERE id = ?", (id,))


class App(tk.Tk):
    """A janela principal: cadastra, lista, edita e exclui roupas."""

    def __init__(self, repo):
        """Monta a janela. Recebe o repositório que ela vai usar."""
        super().__init__()
        self.title("Brechó")
        self.repo = repo
        self.roupas = []                   # os objetos, na ordem das linhas da tela

        self.rotulo_descricao = tk.Label(self, text="Descrição:")
        self.rotulo_descricao.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_descricao = tk.Entry(self, width=25)
        self.campo_descricao.grid(row=0, column=1, padx=8, pady=4)
        self.rotulo_preco = tk.Label(self, text="Preço:")
        self.rotulo_preco.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_preco = tk.Entry(self, width=25)
        self.campo_preco.grid(row=1, column=1, padx=8, pady=4)
        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=2, column=0, columnspan=2, pady=4)

        self.lista = tk.Listbox(self, width=40, height=8)
        self.lista.grid(row=3, column=0, columnspan=2, padx=8, pady=8)
        self.botao_editar = tk.Button(self, text="Editar", command=self.editar)
        self.botao_editar.grid(row=4, column=0, pady=4)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=4, column=1, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=5, column=0, columnspan=2, pady=4)

        self.atualizar_lista()

    def atualizar_lista(self):
        """Busca as roupas no banco e redesenha a lista da tela."""
        self.roupas = self.repo.listar()
        self.lista.delete(0, tk.END)
        for roupa in self.roupas:
            self.lista.insert(tk.END, str(roupa))

    def selecionado(self):
        """Retorna a Roupa da linha marcada, ou None se nada estiver marcado."""
        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.roupas[selecao[0]]

    def adicionar(self):
        """Cadastra a roupa dos campos. Com dado inválido, mostra o erro no aviso."""
        try:
            descricao = self.campo_descricao.get().strip()
            preco = float(self.campo_preco.get())
            roupa = Roupa(descricao, preco)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.repo.salvar(roupa)
        self.campo_descricao.delete(0, tk.END)
        self.campo_preco.delete(0, tk.END)
        self.atualizar_lista()
        self.status.config(text=f"Cadastrado: {roupa.descricao}")

    def excluir(self):
        """Apaga a roupa marcada, depois de perguntar se é isso mesmo."""
        roupa = self.selecionado()
        if roupa is None:
            self.status.config(text="Selecione uma roupa na lista")
            return
        if not messagebox.askyesno("Excluir", f"Excluir {roupa.descricao}?"):
            return
        self.repo.remover(roupa.id)
        self.atualizar_lista()
        self.status.config(text=f"Excluído: {roupa.descricao}")

    def editar(self):
        """Abre a janela de edição com a roupa marcada."""
        roupa = self.selecionado()
        if roupa is None:
            self.status.config(text="Selecione uma roupa na lista")
            return
        JanelaEdicao(self, roupa)          # abre a segunda janela


class JanelaEdicao(tk.Toplevel):
    """A segunda janela: edita uma roupa que já está no banco."""

    def __init__(self, app, roupa):
        """Monta a janela com os campos preenchidos. Recebe a App e a Roupa."""
        super().__init__(app)              # a mãe desta janela é a App
        self.title("Editar roupa")
        self.app = app                     # para chegar ao repositório e à lista
        self.roupa = roupa                 # a roupa que está sendo editada

        self.rotulo_descricao = tk.Label(self, text="Descrição:")
        self.rotulo_descricao.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_descricao = tk.Entry(self, width=25)
        self.campo_descricao.grid(row=0, column=1, padx=8, pady=4)
        self.rotulo_preco = tk.Label(self, text="Preço:")
        self.rotulo_preco.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_preco = tk.Entry(self, width=25)
        self.campo_preco.grid(row=1, column=1, padx=8, pady=4)
        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=2, column=0, columnspan=2, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=2, pady=4)
        self.campo_descricao.insert(0, roupa.descricao)   # já abre preenchido
        self.campo_preco.insert(0, roupa.preco)

    def salvar(self):
        """Grava a edição com o mesmo id, redesenha a lista da App e fecha."""
        try:
            descricao = self.campo_descricao.get().strip()
            preco = float(self.campo_preco.get())
            nova = Roupa(descricao, preco, self.roupa.id)   # o mesmo id: é a mesma roupa
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.repo.atualizar(nova)
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizado: {nova.descricao}")
        self.destroy()


repo = RepositorioRoupas(BANCO)
app = App(repo)
app.mainloop()
