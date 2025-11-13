
import stdiomask
class Conta:
    def __init__(self,titular,saldo,pin):
        self.titular=titular
        self.saldo=saldo
        self.pin=pin
        self.limite=400

    def levantamento(self, valor):
        confirma_pin= stdiomask.getpass('digite pin --> ')
        if confirma_pin==self.pin:
            if valor<=self.limite:
                self.saldo -=valor
                if valor<=self.saldo:
                    print(f'Levantou {valor:.2f} com sucesso')

                else:
                    print(f'Valor de saldo insuficiente')
            else:
                print(f'Valor limite ultrapassado')
        else:
            print(f'Pin incorrecto')

