
import os                                      # importa a bibiloteca OS

os.system('cls')
'''
for c in range (0,5):
    print(c+1)


contador=1
while contador<=5:
    print(contador)
    contador +=1
    '''

numero=1
while numero!= 0:
    numero= int(input('Insere um número--> '))

opcao= ''
while opcao != 4:
    os.system('cls')
    print("--- Calculadora ---")
    print("[ 1 ] – Tabuada")
    print("[ 2 ] – Calculadora")
    print("[ 3 ] – Fatorial")
    print("[ 4 ] – Sair")
    opcao= int (input("--> "))
    if opcao==1:
        print("Escolheste a opção Tabuada")
    if opcao==2:
        print("Escolheste a  opção Calculadora")
    if opcao==3:
        print("Escolheste a opção Fatorial")
    if opcao==4:
        print("Escolheste a opção Sair")
    
    _ = input("Prima ENTER para continuar")

