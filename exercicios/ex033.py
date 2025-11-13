'''
Crie um programa que tenha uma função
que receba 3 parâmetros: inicio, fim e
passo. O programa deve realizar 3
contagens através da função.
a) De 1 até 20, de 2 em 2
b) De 10 até 0, de 1 em 1
c) Contagem personalizada


'''

import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')
limpa_ecra()

def caminhar(inicio, fim, passo):
    if passo == 0:
        passo = 1
        print('Passo alterado para 1')
    if inicio > fim:

        for c in range (inicio,fim,passo):
            print(c)

    else:
        passo = -passo
        for c in range (inicio,fim,passo):
            print(c)

caminhar(1,20,2)
print()
caminhar(10,0,-1)

inicio= int(input ('Inserir inicio--> '))
fim= int(input ('Inserir fim--> '))
passo= int(input ('Inserir passo--> '))
caminhar(inicio,fim,passo)