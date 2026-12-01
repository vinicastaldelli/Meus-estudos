# Aula 16 · Exercício 07 (casa, opcional): tabuada na janela
#
# Uma janela "Tabuada" com um campo self.campo_numero, um botão "Mostrar"
# (self.botao) e um Label self.tabuada.
# - O mostrar() converte o número com int(), num try/except ValueError. Se
#   não der, mostra em vermelho: Digite um número inteiro, como 7
# - Se der, monta um texto com a tabuada de 1 a 10, uma conta por linha,
#   usando um for e "\n" no fim de cada linha, e mostra no Label:
#   7 x 1 = 7
#   7 x 2 = 14
#   ...
#   7 x 10 = 70
# Dica: comece com texto = "" e vá somando cada linha ao texto.
#
# No fim do arquivo, crie o app e abra a janela: app = App() e, na linha
# de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. 7      -> a tabuada do 7, de 7 x 1 = 7 até 7 x 10 = 70, uma conta por linha
#   2. sete   -> Digite um número inteiro, como 7   (em vermelho)
#   3. 2.5    -> Digite um número inteiro, como 7   (em vermelho)
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   int() de texto ......... aula 16, slide 37  https://poo.leoad.com.br/aulas/aula-16/#s37
#   float() no try ......... aula 16, slide 35  https://poo.leoad.com.br/aulas/aula-16/#s35
#   .config() .............. aula 16, slide 23  https://poo.leoad.com.br/aulas/aula-16/#s23
#   testar clicando ....... aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex07.py.
# ============================================================
