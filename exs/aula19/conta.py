class Conta:
    """Conta bancária com saldo que nunca fica negativo."""
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def depositar(self, valor):
        """Soma o valor ao saldo."""
        self.saldo = self.saldo + valor

    def sacar(self, valor):
        """Tira o valor do saldo. Recusa se faltar saldo."""
        if valor > self.saldo:
            raise ValueError("saldo insuficiente")
        self.saldo = self.saldo - valor

c = Conta("Ana")
c.depositar(100)
c.sacar(30)

print(Conta.__doc__)
print(Conta.depositar.__doc__)
print(Conta.sacar.__doc__)
print(f"chave: {len(Conta.__doc__)}-{len(Conta.depositar.__doc__)}-{len(Conta.sacar.__doc__)}-{c.saldo}")