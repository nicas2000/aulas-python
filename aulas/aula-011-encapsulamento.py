import stdiomask
class Conta:
    def __init__(self,titular,saldo,pin):
        self.__titular=titular
        self.__saldo=saldo
        self.__pin=pin
        self.__limite=400


    def get_Saldo(self):
        confirma_pin=stdiomask.getpass('digita pin -->')
        if(confirma_pin  == self.__pin):
            return self.__saldo
        else:
            return None

    def set_Pin(self):
        confirma_pin=stdiomask.getpass('digita pin antigo-->')
        novo_pin=stdiomask.getpass('digita novo pin -->')
        confirma_novo_pin=stdiomask.getpass('Confirma novo pin -->')
        if(confirma_pin == self.set_Pin):
            if(novo_pin == confirma_novo_pin):
                self.__pin=novo_pin
                print('Pin Alterado com sucesso')
            else:
                print('Pin não coincide')
        else:
            print('Pin antigo errado')

    def levantamento(self, valor):
        confirma_pin= stdiomask.getpass('digite pin --> ')
        if confirma_pin==self.__pin:
            if valor<=self.__limite:
                self.saldo -=valor
                if valor<=self.__saldo:
                    print(f'Levantou {valor:.2f} com sucesso')

                else:
                    print(f'Valor de saldo insuficiente')
            else:
                print(f'Valor limite ultrapassado')
        else:
            print(f'Pin incorrecto')

nova_conta=Conta('Ema',500, stdiomask.getpass('Pin:'))

print(nova_conta.__saldo)

nova_conta.__pin=4587