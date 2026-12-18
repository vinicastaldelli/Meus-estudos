# Aula 18 · Exercício 08 (casa, desafio): ingressos inteira e meia
#
# O CRUD da janela com uma hierarquia salva numa tabela só, com a coluna tipo
# e o dicionário TIPOS.
#
# Ingresso (abstrata, com ABC): evento, valor_base e id=None. O __init__ recusa
#   evento vazio e valor_base menor ou igual a zero. preco() é abstrato.
#   __str__: Show da Banda · meia · R$ 40.00
#   (o "meia" vem do atributo de classe tipo, e o valor mostrado é o preco())
# Inteira(Ingresso)   tipo = "inteira", preco() RETORNA o valor_base.
# Meia(Ingresso)      tipo = "meia", preco() RETORNA a metade do valor_base.
# TIPOS = {"inteira": Inteira, "meia": Meia}
#
# RepositorioIngressos: tabela ingressos (id, tipo TEXT NOT NULL, evento TEXT
#   NOT NULL, valor_base REAL NOT NULL). O salvar grava o self.tipo; o
#   listar usa TIPOS[tipo] para criar cada objeto da classe certa. Também
#   atualizar (evento e valor_base, pelo id) e remover.
# CaixaDoShow(tk.Tk): campos Evento e Valor e DOIS botões de cadastrar,
#   "Adicionar inteira" e "Adicionar meia", cada um criando a sua classe.
#   Editar e Excluir como no ex03.
# JanelaEdicao: muda só o evento e o valor; o tipo continua o mesmo. Para
#   criar o objeto novo da mesma classe, com o mesmo id, use
#   TIPOS[self.ingresso.tipo](evento, valor, self.ingresso.id).
#   O campo Valor da janela de edição abre com o valor_base (não com o
#   preco(): a meia de 80 abre com 80.0, não com 40.0).
#
# No fim do arquivo, abra a janela com o banco ao lado do arquivo:
#   repo = RepositorioIngressos(Path(__file__).parent / "ex08.db")
#   app = CaixaDoShow(repo)
#   app.mainloop()
# Depois, faça cada teste na janela, na ordem:
#   1. Evento Show da Banda e valor 80, e clique em Adicionar inteira.
#      Digite de novo Show da Banda e 80, e clique em Adicionar meia.
#      -> Show da Banda · inteira · R$ 80.00 e Show da Banda · meia · R$ 40.00
#   2. Marque a meia e clique em Editar.
#      -> a janela abre com Show da Banda e 80.0 (o valor_base)
#   3. Troque o valor por 60 e clique em Salvar.
#      -> Show da Banda · meia · R$ 30.00: continua meia, agora com 60 de base
#   4. Marque a inteira, clique em Excluir e responda Sim.
#      -> fica só a meia
#   5. Feche a janela no X e rode de novo.
#      -> Show da Banda · meia · R$ 30.00: do banco, voltou como Meia
# Para começar do zero, feche a janela e apague o arquivo ex08.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   classe abstrata ......... aula 08, slide 8  https://poo.leoad.com.br/aulas/aula-08/#s8
#   o tipo em cada filha .... aula 15, slide 8  https://poo.leoad.com.br/aulas/aula-15/#s8
#   TIPOS e a fábrica ....... aula 15, slide 9  https://poo.leoad.com.br/aulas/aula-15/#s9
#   o repositório com tipo ... aula 15, slide 14  https://poo.leoad.com.br/aulas/aula-15/#s14
#   o salvar da edição ...... aula 18, slide 18  https://poo.leoad.com.br/aulas/aula-18/#s18

import sqlite3
import tkinter as tk
from abc import ABC, abstractmethod
from pathlib import Path
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex08.py.
#    (O arquivo ex08.db que o programa cria não precisa ser enviado.)
# ============================================================
