# Aula 16 · Exercício 06 (casa, opcional): contador de pessoas
#
# Uma janela "Portaria do evento" que conta quantas pessoas estão dentro.
# - self.contagem começa em 0 e aparece num Label self.mostrador ("0").
# - Botão "Entrou" (self.botao_entrou): soma 1.
# - Botão "Saiu" (self.botao_saiu): tira 1. Se já estiver em 0, não muda e
#   mostra num Label self.aviso, em vermelho: Ninguém para sair.
# - Botão "Zerar" (self.botao_zerar): volta para 0.
# - Os três botões lado a lado, na mesma linha do grid (colunas 0, 1 e 2),
#   e o mostrador em cima, ocupando as três colunas.
# - Toda vez que a contagem mudar, o mostrador muda junto (config), e o
#   aviso volta a ficar vazio.
#
# No fim do arquivo, crie o app e abra a janela: app = App() e, na linha
# de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Entrou três vezes       -> 3
#   2. Saiu                    -> 2
#   3. Zerar                   -> 0
#   4. Saiu, com 0             -> continua 0, e aparece Ninguém para sair.   (em vermelho)
#   5. Entrou                  -> 1, e o aviso some
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   o atributo lembra ...... aula 16, slide 32  https://poo.leoad.com.br/aulas/aula-16/#s32
#   grid ................... aula 16, slide 16  https://poo.leoad.com.br/aulas/aula-16/#s16
#   command sem parênteses . aula 16, slide 22  https://poo.leoad.com.br/aulas/aula-16/#s22
#   testar clicando ....... aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex06.py.
# ============================================================
