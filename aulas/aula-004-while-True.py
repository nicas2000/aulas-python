
import os 


while True:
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
        break
    
    _ = input("Prima ENTER para continuar")