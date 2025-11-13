'''
Crie um programa que crie uma matriz
3x3 e preencha com valores lidos pelo
teclado. No final mostre a matriz com a
formatação adequada.

Melhore o exercício 28, exibindo no
final.
a) A soma de todos os valores pares.
b) A soma dos valores da segunda coluna.
c) O maior valor da terceira linha


'''




import os   # importa a bibiloteca OS
os.system('cls')

numeros = list() # inicia uma lista numeros
num = list() # inicia uma lista num

# preenche uma matriz 3x3 com um ciclo dentro de outro ciclo
for c in range (0,3): 
    for i in range(0,3): 
        numero= int (input(' Digite um número: '))
        num.append(numero)
    numeros.append(num[:])# insere uma cópia de num
    num.clear()# esvazia num


print(numeros)
soma_pares=0
soma_2_coluna=0
max = 0
for linha in range (0,3):
    for coluna in range(0,3):
        # valida se o numero é par soma em caso afirmativo
        if (numeros[linha][coluna] % 2) == 0: 
            soma_pares = soma_pares + numeros[linha][coluna]
        # soma dos valores da segunda coluna.
        if coluna == 1: 
            soma_2_coluna = soma_2_coluna + numeros[linha][coluna]
        # O maior valor da terceira linha
        if linha == 2:
            if coluna == 0:# apanha o primeiro valor e determina com máximo
                max=numeros[linha][coluna]
            elif numeros[linha][coluna] > max: # compara o proximo valor com o máximo, se maior guarda
                max = numeros[linha][coluna]            


        print(numeros[linha][coluna], end=' ')

    print()
    
print (f'A Soma de todos os números pares: {soma_pares}')# imprime a soma de todos o números pares
print (f'A Soma de todos os números da 2 coluna é: {soma_2_coluna}')# imprime a soma de todos os números da 2 coluna
print (f'O maior valor da 3 linha é: {max}')# imprime o maior valor da linha 3