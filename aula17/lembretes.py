import tkinter as tk
from tkinter import messagebox


class Lembretes(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lembretes")
        self.lembretes = ["dentista", "mercado", "aniversário da mãe", "academia"]

        self.lista = tk.Listbox(self, width=40, height=6)
        self.lista.grid(row=0, column=0, padx=8, pady=8)
        self.botao_apagar = tk.Button(self, text="Apagar", command=self.apagar)
        self.botao_apagar.grid(row=1, column=0, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=2, column=0, pady=4)
        self.atualizar_lista()

    def atualizar_lista(self):
        self.lista.delete(0, tk.END)
        for lembrete in self.lembretes:
            self.lista.insert(tk.END, lembrete)

    def apagar(self):
        selecao = self.lista.curselection()
        if not selecao:
            self.status.config(text="Nada selecionado")
            return
        indice = selecao[0]
        lembrete = self.lembretes[indice]
        if not messagebox.askyesno("Apagar", f"Apagar {lembrete}?"):
            return
        del self.lembretes[indice]
        self.atualizar_lista()


app = Lembretes()
app.mainloop()