# Aula 17 · Exercício 04 (casa, OBRIGATÓRIO): a lista de convidados
#
# Escreva a classe Convidados(tk.Tk), com o título "Convidados" e
# self.convidados nascendo como uma lista vazia, e esta janela: um Entry
# (self.campo), um botão Adicionar, um Listbox (self.lista), um botão
# Excluir, um Label (self.contador) que mostra quantos são, por exemplo:
# 3 convidados, e um Label de aviso (self.status).
#
# atualizar_lista()  apaga o Listbox, insere cada convidado, na mesma ordem
#                    da lista, e atualiza o self.contador.
# adicionar()        lê o nome sem os espaços das pontas. Vazio não entra.
#                    Coloca na lista, limpa o campo e chama
#                    self.atualizar_lista().
# excluir()          sem nenhuma linha marcada, mostra "Marque um nome" no
#                    self.status e para. Senão, pergunta com
#                    messagebox.askyesno("Excluir", "Excluir Ana?") (com o
#                    nome marcado). Se for não, para. Se for sim: tira o nome
#                    da lista com del e chama self.atualizar_lista().
#
# No fim do arquivo, crie o app e abra a janela: app = Convidados() e, na
# linha de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Adicione Ana, Bruno e Carla, um de cada vez.
#      -> 3 linhas, na ordem, 3 convidados, e o campo limpa a cada clique
#   2. Digite só espaços e clique em Adicionar   -> nada muda
#   3. Clique em Excluir sem marcar nada          -> Marque um nome
#   4. Marque o Bruno, clique em Excluir e responda Não
#      -> nada muda: continuam os 3
#   5. Marque o Bruno de novo, clique em Excluir e responda Sim
#      -> ficam Ana e Carla, e 2 convidados
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   o molde ................ aula 17, slide 12  https://poo.leoad.com.br/aulas/aula-17/#s12
#   nada marcado ........... aula 17, slide 8  https://poo.leoad.com.br/aulas/aula-17/#s8
#   excluir com pergunta ... aula 17, slide 22  https://poo.leoad.com.br/aulas/aula-17/#s22
#   esqueceu de apagar ..... aula 17, slide 14  https://poo.leoad.com.br/aulas/aula-17/#s14
#   testar clicando ........ aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk
from tkinter import messagebox

class Convidados(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Convidados")
        self.convidados = []

        self.campo = tk.Entry(self, width=30)
        self.campo.grid(row=0, column=0, padx=8, pady=8)
        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=0, column=1, padx=8, pady=8)
        self.lista = tk.Listbox(self, width=40, height=8)
        self.lista.grid(row=1, column=0, columnspan=3, padx=8, pady=8)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=0, column=2, padx=8, pady=8)
        self.contador = tk.Label(self, text="0 convidados")
        self.contador.grid(row=2, column=0, columnspan=3, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=3, pady=4)
        self.atualizar_lista()

    def atualizar_lista(self):
        self.lista.delete(0, tk.END)
        for convidado in self.convidados:
            self.lista.insert(tk.END, str(convidado))
        self.contador.config(text=f"{len(self.convidados)} convidados")

    def adicionar(self):
        convidado = self.campo.get().strip()
        if convidado == "":
            return
        self.convidados.append(convidado)
        self.campo.delete(0, tk.END)
        self.atualizar_lista()

    def excluir(self):
        selecao = self.lista.curselection()
        if not selecao:
            self.status.config(text="Marque um nome")
            return
        indice = selecao[0]
        nome = self.convidados[indice]
        if messagebox.askyesno("Excluir", f"Excluir {nome}?"):
            del self.convidados[indice]
            self.atualizar_lista()

app = Convidados()
app.mainloop()
# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex04.py.
# ============================================================
