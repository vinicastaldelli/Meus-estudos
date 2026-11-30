import tkinter as tk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Placar do basquete")
        self.pontos = 0
        self.placar = tk.Label(self, text="0", font=("Arial", 36, "bold"))
        self.placar.grid(row=0, column=0, columnspan=3, pady=10)
        self.botao_um = tk.Button(self, text="Lance livre +1", command=self.somar_um)
        self.botao_um.grid(row=1, column=0, padx=5)
        self.botao_tres = tk.Button(self, text="Cesta de três +3", command=self.somar_tres)
        self.botao_tres.grid(row=1, column=1, padx=5)
        self.botao_zerar = tk.Button(self, text="Zerar", command=self.zerar)
        self.botao_zerar.grid(row=1, column=2, padx=5)

    def somar_um(self):                       # pronto: é o modelo para os outros dois
        self.pontos = self.pontos + 1
        self.placar.config(text=str(self.pontos))

    # escreva aqui o somar_tres: soma 3 aos pontos e mostra no placar

    # escreva aqui o zerar: volta os pontos para 0 e mostra no placar


app = App()
app.mainloop()