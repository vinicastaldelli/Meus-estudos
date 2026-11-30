import tkinter as tk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bio do perfil")
        campo = tk.Entry(self, width=30)
        campo.grid(row=0, column=0, padx=5, pady=5)
        self.resultado = tk.Label(self, text="")
        self.botao = tk.Button(self, text="Contar", command=self.contar())
        self.botao.grid(row=0, column=1, padx=5, pady=5)

    def contar(self):
        texto = self.campo.get()
        self.resultado.config(text=f"{len(texto)}/150 caracteres")

app = App()
app.mainloop()