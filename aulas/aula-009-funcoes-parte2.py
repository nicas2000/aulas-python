import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

limpa_ecra()

def calcula_media(valores):
    soma=0
    for numero in valores:
        soma+=numero

    media=soma/len(valores)

    print(f' A média é: {media:.2f} valores.')


lista=[10,10,10,10]
calcula_media(lista)

def soma(a=0,b=0,c=0):
    s=a+b+c
    print(f'A soma é: {s}')

soma(2,4,6)
soma(3,5)
soma()

def soma(a=0,b=0,c=0):
    s=a+b+c
    return s

resultado=soma(2,4,6)
resultado=soma(3,5)
resultado=soma()
print(f'A soma é: {resultado}')

def mostra_menu():
    print('1 - Calculadora')
    print('2 - Tabuada')
    print('3 - Sair')
    opcao= int (input('Inserir Opcção--> '))
    return opcao


def main():
    programa(mostra_menu())

    if option==1:
        print('Escolheu a opcção Calculadora')
    elif option==2:
        print('Escolheu a opcção Tabuada')
    elif option==3:
        print('Escolheu a opcção Sair')
    else:
        print('Opção Inválida')



if __name__ == '__main__':
    main()
       