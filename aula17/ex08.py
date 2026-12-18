# Aula 17 · Exercício 08 (casa, desafio): o pedido da lanchonete
#
# Duas listas na mesma janela: à esquerda o cardápio (fixo, criado no
# __init__) e à direita o pedido, guardado num banco SQLite.
#
# Item                nome, preco e id=None, com from_row, to_params e
#                     __str__: X-salada: R$ 18.50
# RepositorioPedido   salvar(item), listar() e remover(id), com a tabela
#                     itens (id, nome, preco).
# Lanchonete(tk.Tk)   recebe o repositório. Dois Listbox (self.cardapio e
#                     self.pedido), um botão "Adicionar ao pedido", um botão
#                     "Remover do pedido" e um Label:
#                     Total do pedido: R$ 23.50
#   adicionar()       pega o item marcado NO CARDÁPIO e salva no banco um Item
#                     novo, com o mesmo nome e o mesmo preço.
#   remover()         pega o item marcado NO PEDIDO, pergunta com
#                     messagebox.askyesno("Remover", "Remover X-salada?") e,
#                     se for sim, remove do banco pelo id.
#   Depois de cada mudança, o pedido e o total são redesenhados a partir do
#   banco.
#
# No fim do arquivo, abra a janela com o banco ao lado do arquivo:
#   repo = RepositorioPedido(Path(__file__).parent / "ex08.db")
#   app = Lanchonete(repo)
#   app.mainloop()
# Depois, faça cada teste na janela:
#   1. Monte um pedido com três itens, um deles repetido
#      -> o pedido mostra os três, e o total é a soma dos três
#   2. Marque um dos itens repetidos no pedido, clique em Remover e responda Sim
#      -> sai só aquele, e o total cai o preço dele
#   3. Feche a janela no X e rode de novo
#      -> o pedido continua lá, com o mesmo total
# Para começar do zero, feche a janela e apague o arquivo ex08.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   App(repo) .............. aula 17, slide 29  https://poo.leoad.com.br/aulas/aula-17/#s29
#   índice × id ............ aula 17, slide 34  https://poo.leoad.com.br/aulas/aula-17/#s34
#   excluir com pergunta ... aula 17, slide 22  https://poo.leoad.com.br/aulas/aula-17/#s22
#   o banco guarda ......... aula 17, slide 33  https://poo.leoad.com.br/aulas/aula-17/#s33
#   repositório ............ aula 14, slide 28  https://poo.leoad.com.br/aulas/aula-14/#s28

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex08.py.
#    (O arquivo ex08.db que o programa cria não precisa ser enviado.)
# ============================================================
