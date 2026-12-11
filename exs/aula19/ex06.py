# Aula 19 · Exercício 06 (casa, opcional): o molde tipo + TIPOS no seu tema
#
# Traga para este arquivo a hierarquia do seu Projeto 1 (a classe abstrata e
# as filhas) e acrescente o molde da aula 15, como na proposta do Projeto 2:
#   - em cada filha, o atributo de classe tipo = "texto_do_tipo";
#     se o seu Projeto 1 tinha o método tipo(), apague o def tipo() da mãe e
#     das filhas, troque self.tipo() por self.tipo e use o texto minúsculo,
#     igual à chave do TIPOS;
#   - id=None no fim do __init__ e self.id = id;
#   - to_params(): RETORNA a tupla com o tipo primeiro e depois os dados;
#   - from_row(cls, linha): @classmethod que RETORNA cls(...) com os dados
#     da linha (a filha com atributo a mais escreve a sua versão);
#   - TIPOS: o dicionário que liga o texto do tipo à CLASSE, e a função
#     criar_...(linha), que usa o TIPOS e levanta ValueError se o tipo
#     não estiver nele.
#
# Depois, um repositório com o banco ex06.db ao lado deste arquivo
# (Path(__file__).parent): CREATE TABLE IF NOT EXISTS com a coluna tipo,
# salvar(obj) com lastrowid, listar() que usa a sua função criar_...(linha)
# e remover(id).
# Docstring em toda classe e em todo método.
#
# Teste: comece do zero com DROP TABLE IF EXISTS (como nos testes das aulas
# 13 a 17) antes de criar o repositório, salve um objeto de cada filha e
# mostre com print cada objeto da listar() e o isinstance dele com a filha
# certa.


# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex06.py.
# ============================================================
# SAÍDA:
