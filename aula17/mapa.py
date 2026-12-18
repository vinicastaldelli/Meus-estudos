import tkinter as tk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Escolha o mapa")
        self.lista = tk.Listbox(self, width=25, height=4)
        self.lista.grid(row=0, column=0, padx=10, pady=10)
        for mapa in ["Deserto", "Ilha", "Cidade", "Floresta"]:
            self.lista.insert(tk.END, mapa)
        self.botao = tk.Button(self, text="Jogar", command=self.jogar)
        self.botao.grid(row=1, column=0, pady=5)
        self.aviso = tk.Label(self, text="")
        self.aviso.grid(row=2, column=0, pady=5)

    def jogar(self):
        selecao = self.lista.curselection()      # a tupla com a linha marcada: (2,)
        if not selecao:
            self.aviso.config(text="Escolha um mapa antes de jogar!")
            return
        indice = selecao[0]                      # o número da linha
        mapa = self.lista.get(indice)           # o texto da linha
        self.aviso.config(text=f"Você escolheu {mapa} (linha {indice})")

app = App()
app.mainloop()