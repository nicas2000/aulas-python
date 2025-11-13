'''
Crie um programa que crie uma matriz
3x3 e preencha com valores lidos pelo
teclado. No final mostre a matriz com a
formatação adequada.




'''



import os   # importa a bibiloteca OS
os.system('cls')


numeros = list()
num = list()

# preenche uma matriz 3x3 com um ciclo dentro de outro ciclo
for c in range (0,3):
    for i in range(0,3):
        numero= int (input(' Digite um número: '))
        num.append(numero)
    numeros.append(num[:])# insere uma cópia de num
    num.clear()# esvazia num


print(numeros)

'''
Imprime a matriz 
123
456
789
'''

for linha in range (0,3):
    for coluna in range(0,3):
        print(numeros[linha][coluna], end='')# linha 0, coluna 0,1,2    linha 1, coluna 0,1,2  linha 2, coluna 0,1,2

    print()
    