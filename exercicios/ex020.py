'''
Faça um programa que leia um número
inteiro e diga se ele é ou não um
número primo.


'''


import time # importa a bibiloteca time
import os # importa a bibiloteca OS
import math
os.system('cls') # limpa o terminbal
flag=False
numero= int(input('Digite um número-->'))
raiz= int (math.sqrt(numero))
print(raiz)
for c in range(2,raiz+1):
        if numero % c == 0:
          flag=True
          break
        


if flag:
    print(f" {numero} não é número Primo")
    
else:
    print(f"{numero} é número primo")

contador=0
for c in range(1,numero+1):
        
        if numero % c == 0:
          contador += 1
        


if contador == 2:
    print(f"{numero} é número primo")
   
    
else:
     print(f" {numero} não é número Primo")