''''

Crie um programa que leia um numero
inteiro e mostre se é par ou impar.

'''



import time
import os
os.system('cls')

numero=int(input('Escolha um número: '))

if numero % 2 == 0:
    print(f"Número {numero} é Par")
else:
    print(f"Número {numero} é Impar")