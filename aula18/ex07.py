# Aula 18 · Exercício 07 (casa, opcional): excluir de dentro da edição
#
# Copie para este arquivo o seu ex03 inteiro, troque o nome do banco para
# "ex07.db" e coloque um segundo botão na JanelaEdicao, Excluir, ao lado do
# Salvar, que chama um método novo da JanelaEdicao, excluir():
#
# 1. Pergunta com messagebox.askyesno("Excluir", "Excluir Natação?") (com a
#    atividade do treino que está sendo editado). Se for não, para, e a
#    janela de edição continua aberta.
# 2. Se for sim: remove do repositório pelo id do treino (self.treino.id),
#    redesenha a lista da App, mostra "Excluído: Natação" no status da App e
#    fecha a janela de edição.
#
# Pense antes de escrever: dentro da JanelaEdicao, quem é o self? Como você
# chega ao repositório e à lista da App?
#
# Faça cada teste na janela, na ordem, começando sem o ex07.db:
#   1. Cadastre Natação e 45, e Corrida e 30.
#   2. Marque a Natação, clique em Editar e, na janela de edição, em Excluir.
#      Responda Não.
#      -> a janela de edição continua aberta, e a lista não muda
#   3. Clique em Excluir de novo e responda Sim.
#      -> a janela de edição fecha, Excluído: Natação na janela principal,
#         e fica só a Corrida
#   4. Feche a janela no X e rode de novo.
#      -> só a Corrida
# Para começar do zero, feche a janela e apague o arquivo ex07.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   quem é quem ............. aula 18, slide 15  https://poo.leoad.com.br/aulas/aula-18/#s15
#   askyesno ................ aula 17, slide 21  https://poo.leoad.com.br/aulas/aula-17/#s21
#   o salvar da edição ...... aula 18, slide 18  https://poo.leoad.com.br/aulas/aula-18/#s18

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex07.py.
#    (O arquivo ex07.db que o programa cria não precisa ser enviado.)
# ============================================================
