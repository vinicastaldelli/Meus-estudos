# Aula 16 · Exercício 08 (casa, desafio): lista de compras
#
# 1. Classe Item, com nome e quantidade, que se defende sozinha:
#    - nome vazio (depois do strip): raise ValueError("O item precisa de um nome.")
#    - quantidade menor que 1: raise ValueError("A quantidade mínima é 1.")
#    - __str__: 3x Arroz
# 2. Classe App, uma janela "Lista de compras", com:
#    - campos self.campo_item e self.campo_quantidade;
#    - botão "Adicionar" (self.botao_adicionar) e botão "Limpar lista"
#      (self.botao_limpar), lado a lado;
#    - um Label self.lista que mostra todos os itens, um por linha (monte o
#      texto com um for e "\n"), e um Label self.total: "Total: 5 unidades"
#      (a soma das quantidades);
#    - um Label self.status para as mensagens de erro, em vermelho.
# 3. Adicionar: converte a quantidade com int() (texto que não é número
#    inteiro mostra "A quantidade tem que ser um número inteiro."), cria o
#    Item (se recusar, mostra a mensagem dele), guarda na lista self.itens,
#    atualiza a lista e o total na tela, limpa os campos e deixa o status
#    vazio de novo.
#    Limpar lista: esvazia self.itens e atualiza a tela.
# Sem Listbox: ele é assunto da próxima aula. Aqui a lista é um Label.
#
# No fim do arquivo, crie o app e abra a janela: app = App() e, na linha
# de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Arroz e 3        -> na lista, 3x Arroz; Total: 3 unidades
#   2. Feijão e 2       -> na lista, 3x Arroz e 2x Feijão, um por linha; Total: 5 unidades
#   3. item vazio e 1   -> O item precisa de um nome.   (em vermelho)
#   4. Leite e zero     -> A quantidade tem que ser um número inteiro.   (em vermelho)
#   5. Leite e 0        -> A quantidade mínima é 1.   (em vermelho)
#   6. Limpar lista     -> a lista fica vazia; Total: 0 unidades
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   duas recusas ........... aula 16, slide 41  https://poo.leoad.com.br/aulas/aula-16/#s41
#   o atributo lembra ...... aula 16, slide 32  https://poo.leoad.com.br/aulas/aula-16/#s32
#   setter que recusa ...... aula 04, slide 19  https://poo.leoad.com.br/aulas/aula-04/#s19
#   testar clicando ....... aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex08.py.
# ============================================================
