'''

Crie o jogo da adivinha v1.0. O
computador deve “pensar” num número de
0 a 7 e o utilizador deve adivinhar o
número escolhido. O programa deve
apresentar se o utilizador venceu ou
perdeu.

'''



from random import randint
#print(randint(0,10))
import time
import os
os.system('cls')
print('---------------------------------')
print('----  Jogo da Adivinha V1.0  ----')
print('---------------------------------')


time.sleep(1)

_=input("Clique ENTER para continuar")

os.system('cls')

print("Pensei num número entre 0 e 7:")
print("Achas que consegues adivinhar?")

palpite=int(input('--> '))   
aleatorio=randint(0,7)

print('Analisar...')
time.sleep(1)

print (aleatorio)
if palpite == aleatorio:
    print('Parabéns acertou no número')
else:
    print(f'Perdeu, não acertou no número gerado: {aleatorio}')