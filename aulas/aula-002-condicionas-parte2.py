import os
os.system('cls')


print("--- Calculadora ---")
print("[ 1 ] – Tabuada")
print("[ 2 ] – Calculadora")
print("[ 3 ] – Numero Par")
print("[ 4 ] – Sair")
opcao= int(input('--> '))
if opcao==1:
    print("Escolheste a opção Tabuada")
elif opcao==2:
    print("Escolheste a opção Calculadora")

elif opcao==3:
    print("Escolheste a opção Numero Par")
    par=int(input('digite um número --> '))
    if((par % 2) ==0):
        print("O número é par")
    else:
        print("O número é impar")

elif opcao==4:
    print("Escolheste a opção Sair")
else:
    print("Escolheste a opção errada")