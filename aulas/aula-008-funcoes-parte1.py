import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

def separador():
    print('---------------')

def cabecalho(msg):
    separador()
    print(f'{msg}')
    separador()

def tabuada(numero):
    for c in range^(0,10):
        print(f'{numero} * {c} = {numero * (c+1)}')

def soma(num1, num2):
    print(f'{num1} + {num2} = {num1 + num2}')

def contador(*num):
    valor=0;
    for valor in num:
        valor +=num

    print(valor)

def conta_lista(lista):
    for num in lista:
        print(f'-> {num}')


limpa_ecra()
cabecalho('Calculadora')
cabecalho('Tabuada')
cabecalho('Soma')


