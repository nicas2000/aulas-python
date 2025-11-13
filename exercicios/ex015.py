'''
Crie um programa que leia dois números
inteiros e compare-os da seguinte
forma:
- O primeiro número é maior;
- O segundo número é maior;
- Os números são iguais

'''
import time
import os
os.system('cls')

numero1=int(input('Escolha um número: '))
numero2=int(input('Escolha outro número: '))

if numero1 > numero2:
    print(f"Número {numero1} é maior")
elif numero1 < numero2:
    print(f"Número {numero2} é maior")
else:
    print(f"O número {numero1} é igual ao número {numero2}")