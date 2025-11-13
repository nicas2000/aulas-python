'''
Faça um programa que leia 5 números
inteiros e mostre a soma desses
números.


'''


import time # importa a bibiloteca time
import os # importa a bibiloteca OS
os.system('cls') # limpa o terminbal
soma=0
texto=''
for c in range(0,5):
    numero= int(input(f'Digite {c+1}º número-->'))
    soma += numero
    texto+= numero + '+'
    print(numero)

print(soma)