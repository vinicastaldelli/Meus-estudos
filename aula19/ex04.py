# Aula 19 · Exercício 04 (casa, OBRIGATÓRIO): documente a locadora
#
# O código abaixo já funciona, mas não tem nenhuma docstring.
# 1. Escreva uma docstring em TODA classe e em TODO método, com as suas
#    palavras. Comece pelo verbo: Retorna, Cria, Guarda, Procura...
#    O buscar levanta um erro: diga qual na docstring dele.
# 2. Use uma docstring de várias linhas (resumo, linha em branco, detalhes)
#    em pelo menos um método.
# 3. No fim do arquivo, cole a sua função sem_docstring do ex03 e mostre
#    com print que ela devolve [] para a lista com todas as classes e
#    métodos. Mostre também, com print, a docstring da Frota e a do buscar.
#
# Não mexa no código dos métodos.

from abc import ABC, abstractmethod

class VeiculoNaoEncontradoError(Exception):
    """Representa um veículo que a placa não está na frota."""

class Veiculo(ABC):
    """Representa um veículo que pode ser alugado."""
    def __init__(self, placa, dias):
        """Cria um veículo com a placa e o número de dias."""
        self.placa = placa
        self.dias = dias

    @abstractmethod
    def diaria(self):
        """Retorna o valor cobrado por um dia de aluguel."""
        pass

    def aluguel(self):
        """Retorna o valor total do aluguel."""
        return self.diaria() * self.dias

    def __str__(self):
        """Retorna os dados do veículo em texto."""
        return f"{self.placa}: {self.dias} dias, R$ {self.aluguel():.2f}"

class Carro(Veiculo):
    """Representa um carro da locadora."""
    def diaria(self):
        """Retorna o valor da diária de um carro"""
        return 120

class Moto(Veiculo):
    """Representa uma moto da locadora."""
    def diaria(self):
        """Retorna o valor da diária de uma moto."""
        return 70

class Frota:
    """Guarda os veículos da locadora usando as placas como códigos."""
    def __init__(self):
        """Cria uma frota vazia."""
        self.veiculos = {}

    def adicionar(self, veiculo):
        """Guarda um veículo na frota pela sua placa."""
        self.veiculos[veiculo.placa] = veiculo

    def buscar(self, placa):
        """Procura um veículo pela placa.

        Recebe: a placa do veículo.
        Retorna: o veículo encontrado.
        Erro: VeiculoNaoEncontradoError se a placa não existir."""
        if placa not in self.veiculos:
            raise VeiculoNaoEncontradoError(f"placa {placa} não encontrada")
        return self.veiculos[placa]

    def faturamento(self):
        """Retorna a soma dos valores de aluguel de todos os veículos."""
        total = 0
        for veiculo in self.veiculos.values():
            total = total + veiculo.aluguel()
        return total

def sem_docstring(itens):
    """Retorna os nomes dos itens que não têm docstring."""
    faltando = []
    for item in itens:
        if item.__doc__ is None:
            faltando.append(item.__name__)
    return faltando

todos = [
    VeiculoNaoEncontradoError,
    Veiculo, Veiculo.__init__, Veiculo.diaria, Veiculo.aluguel, Veiculo.__str__,
    Carro, Carro.diaria,
    Moto, Moto.diaria,
    Frota, Frota.__init__, Frota.adicionar, Frota.buscar, Frota.faturamento,
    sem_docstring,
]

print(sem_docstring(todos))
print(Frota.__doc__)
print(Frota.buscar.__doc__)
# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex04.py.
# ============================================================
# SAÍDA:
# []
# Guarda os veículos da locadora usando as placas como códigos.
# Procura um veículo pela placa.

# Recebe: a placa do veículo.
# Retorna: o veículo encontrado.
# Erro: VeiculoNaoEncontradoError se a placa não existir.