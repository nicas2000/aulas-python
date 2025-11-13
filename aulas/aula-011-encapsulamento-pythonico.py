import stdiomask
class Conta:
    import os   # importa a bibiloteca OS
    os.system('cls')
    def __init__(self,titular,saldo,pin):
        self.__titular=titular
        self.__saldo=saldo
        self.__pin=pin
        self.__limite=400

    @property
    def saldo(self):
        return self.__saldo
    
    @saldo.setter
    def saldo(self, saldo):
        self.__saldo=saldo



nova_conta=Conta('Ema',500,'1234')

print(nova_conta.saldo)

nova_conta.saldo=1000

print(nova_conta.saldo)