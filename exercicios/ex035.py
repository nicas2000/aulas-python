'''
Crie um programa com uma função chamada
fatorial(), que receba dois parâmetros:
o primeiro será o número a calcular o
fatorial e o segundo será opcional e
lógico que indique se será exibido no
ecrã ou não o processo de cálculo do
fatorial.

'''



import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

limpa_ecra()

def fatorial(valor, mostra=False):
    '''
    -> Calcula o fatorial de um número com possibildade de mostrar o processo

      -> convert temparatura de Celsius em Fahrenheit
    param valor -- é o numero a calcular
    param mostra -- é opcional permite imprimir a expressão
    return: sem retorno


    '''

    fact=0
    for c in range(0, (valor-1)):
        if c==0:
            fact=valor*(valor-(c+1))
        else:
            fact=fact*(valor-(c+1))
       # elif c<(valor-1):
           # fact=fact*(valor-(c+1))
        

    if not mostra:
        print(f'{valor}! = {fact}')
    else:
        print(f'{valor} x ', end='')
        for x in range(valor-1, 0,  -1):
            if( x==1):
                print(f'{x} = {fact}')
            else:
                print(f'{x} x', end=' ')

         



fatorial(5,True)
    


        
    


