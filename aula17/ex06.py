# Aula 17 · Exercício 06 (casa, opcional): o cardápio com busca
#
# Produto             nome e preco, com __str__: Coxinha: R$ 7.50
# Cardapio(tk.Tk)     no __init__, self.produtos já nasce com pelo menos
#                     6 produtos, e self.visiveis é a lista do que está na
#                     tela agora (no começo, todos).
#                     Janela: um Entry de busca, um botão Buscar, um botão
#                     Mostrar todos, um Listbox, um botão Ver preço e um Label.
#   atualizar_lista() redesenha o Listbox a partir de self.visiveis.
#   buscar()          self.visiveis vira só os produtos cujo nome contém o
#                     texto digitado (texto in produto.nome dá True quando o
#                     texto aparece dentro do nome) e redesenha. A busca
#                     diferencia maiúsculas: "cox" não acha "Coxinha".
#   mostrar_todos()   self.visiveis volta a ser a lista inteira e redesenha.
#   ver_preco()       sem linha marcada, mostra "Marque um produto" no Label.
#                     Senão, mostra, por exemplo: Coxinha custa R$ 7.50
#                     ATENÇÃO: o índice da linha marcada vale para
#                     self.visiveis, e não para self.produtos.
#
# No fim do arquivo, crie o app e abra a janela: app = Cardapio() e, na
# linha de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Busque um pedaço de nome que aparece em 2 ou 3 produtos
#      -> só esses produtos ficam na lista
#   2. Marque a 2ª linha e clique em Ver preço
#      -> o nome e o preço são os do produto marcado, e não os do 2º
#         produto do cardápio inteiro
#   3. Clique em Ver preço sem marcar nada   -> Marque um produto
#   4. Clique em Mostrar todos               -> o cardápio inteiro volta
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   objeto na lista ........ aula 17, slide 19  https://poo.leoad.com.br/aulas/aula-17/#s19
#   linha marcada .......... aula 17, slide 7  https://poo.leoad.com.br/aulas/aula-17/#s7
#   nada marcado ........... aula 17, slide 8  https://poo.leoad.com.br/aulas/aula-17/#s8
#   o molde ................ aula 17, slide 12  https://poo.leoad.com.br/aulas/aula-17/#s12
#   testar clicando ........ aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex06.py.
# ============================================================
