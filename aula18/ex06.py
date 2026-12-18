# Aula 18 · Exercício 06 (casa, opcional): o total de minutos
#
# Copie para este arquivo o seu ex03 inteiro (o diário de treinos), troque o
# nome do banco para "ex06.db" e acrescente um Label novo na janela,
# self.total, embaixo do status, que mostra quantos treinos existem e a soma
# dos minutos:
#
#     3 treinos · 125 min
#     1 treino · 45 min        (no singular)
#     Nenhum treino            (com a lista vazia)
#
# Quem atualiza o texto é o atualizar_lista(), logo depois de redesenhar o
# Listbox, somando os minutos de self.treinos com um for. Assim o total fica
# certo depois de adicionar, editar e excluir, sem mexer em nenhum dos três.
#
# Faça cada teste na janela, na ordem, começando sem o ex06.db:
#   1. Rode.                                  -> Nenhum treino
#   2. Cadastre Natação e 45.                 -> 1 treino · 45 min
#   3. Cadastre Corrida e 30, e Yoga e 50.    -> 3 treinos · 125 min
#   4. Edite a Corrida: minutos 40, Salvar.   -> 3 treinos · 135 min
#   5. Exclua a Yoga, respondendo Sim.        -> 2 treinos · 85 min
#   6. Feche a janela no X e rode de novo.    -> 2 treinos · 85 min
# Para começar do zero, feche a janela e apague o arquivo ex06.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   a lista manda ........... aula 17, slide 11  https://poo.leoad.com.br/aulas/aula-17/#s11
#   o salvar da edição ...... aula 18, slide 18  https://poo.leoad.com.br/aulas/aula-18/#s18
#   testar clicando ......... aula 18, slide 27  https://poo.leoad.com.br/aulas/aula-18/#s27

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex06.py.
#    (O arquivo ex06.db que o programa cria não precisa ser enviado.)
# ============================================================
