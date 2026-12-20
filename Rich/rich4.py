from rich import print
from rich import inspect # é para o conteudo do objeto tipo um __doc__ so q melhor
class Conta_bancaria:
    """
    Cria uma conta bancaria e permite fazer saques e depositios
    """
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo
        print(f"Conta {self.id} cirada com sucesso. Saldo atual de R${self.saldo:,.2f}")

    def __str__(self):
        return f"A conta {self.id} de {self.titular} tem R${self.saldo:,.2f} de saldo"

    def depositar(self, valor):
        self.saldo += valor
        print(f"deposito de R${valor:,.2f} autorizado na conta {self.id}")

    def sacar(self, valor):
        if valor > self.saldo:
            print("VAI TOMAR NO CU ARROMBADO SE N TEM DINHEIRO")
        else:
            self.saldo -= valor
            print(f"deposito de R${valor:,.2f} autorizado na conta {self.id}")

c1 = Conta_bancaria(123,"Gustavo", 3000)
c1.depositar(500)
c1.sacar(5000)
inspect(c1)
