
class ContaBancaria:
    import os   # importa a bibiloteca OS
    os.system('cls')
    def __init__(self,nib,titular,saldo,limite):
        self.__nib=nib
        self.__titular=titular
        self.__saldo=saldo
        self.__limite=limite

    def get_nib(self):
        return self.__nib
    
    def get_titular(self):
        return self.__titular


    def get_saldo(self):
        return self.__saldo
    
    def get_Limite(self):
        return self.__limite
    
    def set_nib(self, novo_nib):
        self.__nib= novo_nib
    
    def set_titular(self, novo_tit):
        self.__titular= novo_tit

    def set_saldo(self, novo_saldo):
        self.__saldo= novo_saldo

    def set_limite(self, novo_lim):
        self.__limite= novo_lim

nova_conta=ContaBancaria('PT5041245789','Ema',5000,400)

print(nova_conta.get_nib())
print(nova_conta.get_titular())
print(nova_conta.get_saldo())
print(nova_conta.get_Limite())

nova_conta.set_saldo(10000)
print(nova_conta.get_saldo())