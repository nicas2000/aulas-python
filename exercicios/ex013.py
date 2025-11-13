'''
Crie um programa que leia um número
inteiro introduzido pelo utilizador e
que simule um radar de velocidade.
>80km/h multado
<=80km/h não multado
A multa são 100€ + 7€ por cada km/h
acima


'''

#from random import randint
#print(randint(0,10))
import time
import os
os.system('cls')



velocidade=int(input('Velocidade --> '))

LIMITE_VELOCIDADE=80

if velocidade>LIMITE_VELOCIDADE:
    print("Multado..")
    print("A calcular multa", end='', flush=True)
    time.sleep(1)
    print ('.', end='',flush=True)
    time.sleep(1)
    print ('.', end='',flush=True)
    time.sleep(1)
    print ('.',flush=True)
    multa=100+((velocidade-LIMITE_VELOCIDADE)*7)
    print(f'A multa é de {multa:.2f}€')

else:
    print("Boa Viagem")