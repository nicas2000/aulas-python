'''
Crie um programa que tenha uma função
que converta a temperatura de Celsius
para Fahrenheit.


'''



import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

limpa_ecra()

def conversor(temperatura):
    '''
    -> convert temparatura de Celsius em Fahrenheit
    param temperatura -- é o valor da temperatura em celsius
    return: sem retorno
    
    '''
    print(f'Os {temperatura} em Celsius resultam em {temperatura*1.8+32} Fahrenheit')


conversor(20)

help(conversor)
