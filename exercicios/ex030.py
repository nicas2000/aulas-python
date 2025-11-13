'''
Cria um programa que crie palpites para
o Euromilhões. O programa deve
perguntar quantas chaves serão geradas
e deve sortear aleatoriamente 5 números
de 1 a 50 [sem repetir] e 2 estrelas de
1 a 12 [sem repetir]. Cada sorteio deve
ser guardado numa lista composta.


'''

from random import randint
import os   # importa a bibiloteca OS
os.system('cls')

chaves = list() #lista de chaves completas com indicação da chave, 5 números e 2 estrelas
palpites = list() #lista que guarda palpites, 5 numeros 
numeros=list() #lista que guarda 5 numeros
estrelas=list() #lista que guarda 2 estrelas

num=int(input('Qual o número de paplites --> ')) #números de chaves introduzida pelo utilizador

# preenche o número de chaves escolhida pelo utilizador
for c in range (0,num): 
    # gera 5 números aleatórios guarda-os na lista numeros
    palpites.append(f'chave {c+1}')
    for i in range(0,5):
        #entra num ciclo para adicionar só numeros que não existam na lista
        while True:
            #gera um número aleatório entre 1 e 50
            aleatorio=randint(1,50)
            #verifica se o numero já existe na lista, senão adiciona à lista e sai do ciclo
            if aleatorio not in numeros:
                numeros.append(aleatorio)
                break
            else:
                continue
        palpites.append(numeros[:]) #adciona uma cópia de numeros à lista palpites
        numeros.clear()
   # gera 2 estrelas aleatórios guarda-os na lista numeros
    for x in range(0,2):
       
        while True:
            #gera uma estrela aleatório entre 1 e 12
            star=randint(1,12)
            if star not in estrelas:
                estrelas.append(star)
                break
            else:
                continue
        palpites.append(estrelas[:]) #adciona uma cópia de estrelas à lista palpites
        estrelas.clear()

    print(palpites)   
    chaves.append(palpites[:])# insere uma cópia de palpites
    palpites.clear()# esvazia palpites