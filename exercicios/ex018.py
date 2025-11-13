'''
Faça um programa que simule uma
contagem regressiva para a passagem de
ano, de 10 até 0, com 1 segundo de
pausa entre eles.
'''


import time # importa a bibiloteca time
import os # importa a bibiloteca OS
os.system('cls') # limpa o terminbal

for c in range(10,0,-1):
    os.system('cls')
    print(c)
    time.sleep(1)
os.system('cls')
print('Feliz ano 2026')