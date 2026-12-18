import tkinter as tk


class Sabor:
    def __init__(self, nome, id):
        self.id = id
        self.nome = nome

    def __str__(self):
        return self.nome


class RepositorioSabores:                    # de mentira: um dicionário id -> nome
    def __init__(self, nomes):
        self.nomes = nomes

    def listar(self):
        return [Sabor(nome, id) for id, nome in self.nomes.items()]
    
    def atualizar(self, id, novo_nome):
        if id in self.nomes:
            self.nomes[id] = novo_nome

class App(tk.Tk):
    def __init__(self, repo):
        super().__init__()
        self.title("Sorveteria")
        self.repo = repo
        self.sabores = []
        self.lista = tk.Listbox(self, width=25, height=4)
        self.lista.grid(row=0, column=0, padx=10, pady=10)
        self.botao_editar = tk.Button(self, text="Editar", command=self.editar)
        self.botao_editar.grid(row=1, column=0, pady=5)
        self.status = tk.Label(self, text="")
        self.status.grid(row=2, column=0, pady=5)
        self.atualizar_lista()

    def atualizar_lista(self):
        self.sabores = self.repo.listar()
        self.lista.delete(0, tk.END)
        for sabor in self.sabores:
            self.lista.insert(tk.END, str(sabor))

    def editar(self):
        selecao = self.lista.curselection()
        if not selecao:
            self.status.config(text="Selecione um sabor para editar.")
            return
        sabor = self.sabores[selecao[0]]
        JanelaEdicao(self, sabor)


class JanelaEdicao(tk.Toplevel):
    def __init__(self, app, sabor):
        super().__init__(app)
        self.title("Editar sabor")
        self.app = app
        self.sabor = sabor

        tk.Label(self, text="Editar sabor:").grid(row=0, column=0, padx=10, pady=10)
        self.campo = tk.Entry(self, width=20)
        self.campo.insert(0, sabor.nome)
        self.campo.grid(row=0, column=1, padx=10, pady=10)

        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=1, column=0, columnspan=2, pady=10)

    def salvar(self):
        novo_nome = self.campo.get().strip()
        if novo_nome:
            self.app.repo.atualizar(self.sabor.id, novo_nome)
            self.app.atualizar_lista()
            self.destroy()
        else:
            tk.Label(self, text="O nome não pode estar vazio!", fg="red").grid(row=2, column=0, columnspan=2)


repo = RepositorioSabores({7: "Açaí", 8: "Pistache", 9: "Milho verde"})
app = App(repo)
app.mainloop()