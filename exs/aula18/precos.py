class Roupa:
    def __init__(self, descricao, preco, id=None):
        self.id = id
        self.descricao = descricao
        self.preco = preco

    def __str__(self):
        return f"{self.descricao}: R$ {self.preco:.2f}"


class RepositorioRoupas:                     # de mentira: um dicionário id -> roupa
    def __init__(self):
        self.roupas = {}
        self.proximo_id = 1

    def salvar(self, roupa):
        roupa.id = self.proximo_id
        self.roupas[roupa.id] = roupa
        self.proximo_id = self.proximo_id + 1

    def listar(self):
        return [roupa for roupa in self.roupas.values()]

    def atualizar(self, roupa):
        if roupa.id in self.roupas:
            self.roupas[roupa.id] = roupa


repo = RepositorioRoupas()
repo.salvar(Roupa("Jaqueta jeans", 54))
repo.salvar(Roupa("Vestido floral", 60))
repo.salvar(Roupa("Calça de linho", 80))

repo.atualizar(Roupa("Jaqueta jeans", 45, 1))   # o id 1 existe: troca
repo.atualizar(Roupa("Vestido floral", 50))     # sem id: não acha nenhuma
repo.atualizar(Roupa("Boné", 20, 9))            # o id 9 não existe: nada muda

for roupa in repo.listar():
    print(roupa.id, roupa)
# 1 Jaqueta jeans: R$ 45.00
# 2 Vestido floral: R$ 60.00
# 3 Calça de linho: R$ 80.00
print(len(repo.listar()), "roupas")          # 3 roupas