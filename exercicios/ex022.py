'''
Crie o jogo da adivinha v2.0. O
computador deve “pensar” num número de
0 a 10 e o utilizador deve adivinhar o
número escolhido. Só que agora o
jogador vai tentar adivinhar até
acertar. A cada tentativa, o programa
deve informar se é “mais acima” ou
“mais abaixo”. No final mostre quantas
tentativas foram necessárias.


'''


import os                                      # importa a bibiloteca OS
from random import randint

os.system('cls')



print('---------------------------------')
print('----  Jogo da Adivinha V2.0  ----')
print('---------------------------------')

aleatorio=randint(0,10) #númerp aleatório ferado pelo programa

contador=0
while True: #enquanto verdadeiro
    contador +=1 #incrementa tentativa
   
    tentativa= int( input("digite a sua escolha--> ")) #tentativa do utilizador
    if tentativa==aleatorio: #compara a tentativa com o aleatório
        print('Parabens, acertou no número')
        break #sair do ciclo
    elif tentativa<aleatorio: #se a tentativa for menor
        print('Não acertou, o número aleatório é maior')
    elif tentativa>aleatorio: #se a tentativa for maior
        print('Não acertou, o número aleatório é menor')

    _ = input("Prima ENTER para continuar")

print(f'Precisou de {contador} tentativas para acertar no número aleatório {aleatorio}')