# Aula 16 · Exercício 05 (casa, OBRIGATÓRIO): agenda de contatos
#
# 1. Crie a classe Contato, com nome e telefone, que se defende sozinha:
#    - setter do nome: tira os espaços das pontas; se ficar vazio,
#      raise ValueError("O nome não pode ficar vazio.")
#    - setter do telefone: tira os espaços das pontas; se ficar com menos de
#      8 caracteres, raise ValueError("O telefone precisa de pelo menos 8 caracteres.")
#    - __str__: Ana (62 99999-0000)
# 2. Crie a classe App, uma janela com o título "Agenda", com dois campos
#    (self.campo_nome e self.campo_telefone), um botão "Salvar" que chama
#    self.salvar, um rótulo self.status e um rótulo self.total, que começa
#    com o texto "Contatos: 0". A App guarda os contatos em self.contatos.
# 3. O salvar() cria o Contato num try/except ValueError as erro:
#    - se o Contato recusar, mostra a mensagem dele em vermelho;
#    - se der certo, coloca na lista, mostra "Salvo: Ana (62 99999-0000)"
#      em verde, atualiza o total ("Contatos: 1") e limpa os dois campos.
#
# No fim do arquivo, crie o app e abra a janela: app = App() e, na linha
# de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Ana e 62 99999-0000   -> Salvo: Ana (62 99999-0000)   (em verde),
#                             Contatos: 1, e os dois campos ficam vazios
#   2. nome vazio e 62 98888-1111   -> O nome não pode ficar vazio.   (em vermelho),
#                             e o total continua em Contatos: 1
#   3. Bia e 1234            -> O telefone precisa de pelo menos 8 caracteres.   (em vermelho)
#   4. Bia e 62 98888-1111   -> Salvo: Bia (62 98888-1111), e Contatos: 2
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   duas recusas ........... aula 16, slide 41  https://poo.leoad.com.br/aulas/aula-16/#s41
#   o objeto que se defende . aula 16, slide 39  https://poo.leoad.com.br/aulas/aula-16/#s39
#   except ... as erro ..... aula 04, slide 15  https://poo.leoad.com.br/aulas/aula-04/#s15
#   setter que recusa ...... aula 04, slide 19  https://poo.leoad.com.br/aulas/aula-04/#s19
#   testar clicando ....... aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex05.py.
# ============================================================
