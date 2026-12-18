# Aula 17 · Exercício 07 (casa, opcional): as tarefas em ordem
#
# Tarefa              titulo e prioridade (de 1 a 5), com
#                     __str__: [3] Lavar o carro
# Tarefas(tk.Tk)      no __init__, self.tarefas já nasce com 5 tarefas.
#                     Janela: um Listbox e três botões: Por título,
#                     Por prioridade e Concluir.
#   atualizar_lista() redesenha o Listbox a partir de self.tarefas.
#   por_titulo()      self.tarefas vira sorted(self.tarefas, key=lambda ...)
#                     pelo título, e redesenha.
#   por_prioridade()  o mesmo, pela prioridade, da maior para a menor
#                     (reverse=True).
#   concluir()        sem linha marcada, não faz nada. Senão, pergunta com
#                     messagebox.askyesno("Concluir", "Concluir Lavar o carro?")
#                     e, se for sim, tira da lista a tarefa da linha marcada
#                     e redesenha.
#
# No fim do arquivo, crie o app e abra a janela: app = Tarefas() e, na
# linha de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Clique em Por prioridade   -> a de prioridade 5 em cima, a de 1 embaixo
#   2. Marque a primeira linha, clique em Concluir e responda Sim
#      -> sai a tarefa de maior prioridade
#   3. Clique em Por título
#      -> as 4 que sobraram, em ordem alfabética: saiu a tarefa certa?
#   4. Marque uma linha, clique em Concluir e responda Não   -> nada muda
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   lambda ................. aula 10, slide 25  https://poo.leoad.com.br/aulas/aula-10/#s25
#   reverse=True ........... aula 10, slide 22  https://poo.leoad.com.br/aulas/aula-10/#s22
#   excluir com pergunta ... aula 17, slide 22  https://poo.leoad.com.br/aulas/aula-17/#s22
#   a lista manda .......... aula 17, slide 11  https://poo.leoad.com.br/aulas/aula-17/#s11
#   testar clicando ........ aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex07.py.
# ============================================================
