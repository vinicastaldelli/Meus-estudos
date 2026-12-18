import tkinter as tk


class Jogo:
    def __init__(self, nome, horas, id=None):
        if nome == "":
            raise ValueError("o nome não pode ficar vazio")
        if horas <= 0:
            raise ValueError("as horas têm que ser maiores que zero")
        self.id = id
        self.nome = nome
        self.horas = horas

    def __str__(self):
        return f"{self.nome}: {self.horas} h"


class RepositorioJogos:                      # de mentira: um dicionário id -> jogo
    def __init__(self):
        self.jogos = {}
        self.proximo_id = 1

    def salvar(self, jogo):
        jogo.id = self.proximo_id
        self.jogos[jogo.id] = jogo
        self.proximo_id = self.proximo_id + 1

    def listar(self):                        # em ordem de nome, como o ORDER BY
        return sorted(self.jogos.values(), key=lambda jogo: jogo.nome)

    def atualizar(self, jogo):
        if jogo.id in self.jogos:
            self.jogos[jogo.id] = jogo


class App(tk.Tk):
    def __init__(self, repo):
        super().__init__()
        self.title("Jogos zerados")
        self.repo = repo
        self.jogos = []                      # os objetos, na ordem das linhas da tela
        self.lista = tk.Listbox(self, width=30, height=5)
        self.lista.grid(row=0, column=0, padx=10, pady=10)
        self.botao_editar = tk.Button(self, text="Editar", command=self.editar)
        self.botao_editar.grid(row=1, column=0, pady=5)
        self.status = tk.Label(self, text="")
        self.status.grid(row=2, column=0, pady=5)
        self.atualizar_lista()

    def atualizar_lista(self):
        self.jogos = self.repo.listar()
        self.lista.delete(0, tk.END)
        for jogo in self.jogos:
            self.lista.insert(tk.END, str(jogo))

    def editar(self):
        pass  # apague este pass e escreva o método


class JanelaEdicao(tk.Toplevel):
    def __init__(self, app, jogo):
        super().__init__(app)
        self.title("Editar jogo")
        self.app = app
        self.jogo = jogo
        self.campo_nome = tk.Entry(self, width=20)
        self.campo_nome.grid(row=0, column=0, padx=10, pady=5)
        self.campo_horas = tk.Entry(self, width=20)
        self.campo_horas.grid(row=1, column=0, padx=10, pady=5)
        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=2, column=0, pady=5)
        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, pady=5)
        self.campo_nome.insert(0, jogo.nome)
        self.campo_horas.insert(0, jogo.horas)

    def salvar(self):
        try:
            nome = self.campo_nome.get().strip()
            horas = int(self.campo_horas.get())
            novo = Jogo(nome, horas, self.jogo.id)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.repo.atualizar(novo)
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizado: {novo.nome}")
        self.destroy()


repo = RepositorioJogos()
repo.salvar(Jogo("Minecraft", 120))
repo.salvar(Jogo("Among Us", 15))
repo.salvar(Jogo("Hollow Knight", 40))
app = App(repo)
app.mainloop()