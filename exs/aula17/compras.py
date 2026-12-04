import tkinter as tk


class Compras(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Compras")
        self.itens = []

        self.campo = tk.Entry(self, width=25)
        self.campo.grid(row=0, column=0, padx=8, pady=8)
        self.botao = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao.grid(row=0, column=1, padx=8, pady=8)
        self.lista = tk.Listbox(self, width=35, height=6)
        self.lista.grid(row=1, column=0, columnspan=2, padx=8, pady=8)

    def atualizar_lista(self):
        self.lista.delete(0, tk.END)
        for item in self.itens:
            self.lista.insert(tk.END, item)

    def adicionar(self):
        item = self.campo.get().strip()
        if item == "":
            return
        self.itens.append(item)
        self.campo.delete(0, tk.END)
        self.atualizar_lista()


app = Compras()
app.mainloop()