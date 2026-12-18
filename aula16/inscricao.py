import tkinter as tk

class Jogador:
    def __init__(self, nick, idade):
        self.nick = nick
        self.idade = idade

    @property
    def nick(self):
        return self._nick

    @nick.setter
    def nick(self, valor):
        if valor.strip() == "":
            raise ValueError("O nick não pode ficar vazio.")
        self._nick = valor.strip()

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if valor < 16:
            raise ValueError("Idade mínima: 16 anos.")
        self._idade = valor


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Campeonato de e-sports")
        self.inscritos = []
        self.campo_nick = tk.Entry(self, width=20)
        self.campo_nick.grid(row=0, column=0, padx=5, pady=5)
        self.campo_idade = tk.Entry(self, width=5)
        self.campo_idade.grid(row=0, column=1, padx=5, pady=5)
        self.botao = tk.Button(self, text="Inscrever", command=self.inscrever)
        self.botao.grid(row=1, column=0, columnspan=2, pady=5)
        self.status = tk.Label(self, text="")
        self.status.grid(row=2, column=0, columnspan=2, pady=5)

    def inscrever(self):
        nick = self.campo_nick.get()
        try:
            idade = ___(self.campo_idade.get())
        except __________:
            self.status.config(text="A idade tem que ser um número inteiro.", fg="red")
            return
        try:
            jogador = Jogador(nick, idade)
        except ValueError __ erro:
            self.status.config(text=str(erro), fg="red")
            return
        self.inscritos.______(jogador)
        self.status.config(text=f"Inscrição feita: {jogador.nick}", fg="green")


app = App()
app.mainloop()
# teste na janela, um de cada vez (nick, idade -> o que aparece):
#   ana_gg, 17         -> Inscrição feita: ana_gg (verde)
#   brunao, dezoito    -> A idade tem que ser um número inteiro. (vermelho)
#   caiozin, 15        -> Idade mínima: 16 anos. (vermelho)
#   só espaços, 20     -> O nick não pode ficar vazio. (vermelho)
#   duda.exe, 16.5     -> A idade tem que ser um número inteiro. (vermelho)