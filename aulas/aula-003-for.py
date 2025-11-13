import time # importa a bibiloteca time
import os # importa a bibiloteca OS
os.system('cls') # limpa o terminbal


'''
for c in range (0:6):

'''

# o range do ciclo for pede 2 parametros obrgatórios
# range(inicio,fim)
#um parametro opcional Step
fim= int (input('Digite o fim-->'))
for count in range(0,fim,2):
    print(f'Estou a repetir {count+1}')


numero=int (input('Digite um número-->'))
print(f"----    TABUADA DO {numero}    ----")
for count in range(0,10):
    
   print (f' {numero} * {count+1} = {numero*(count+1)}')
  
soma=0

for c in range(0,5):
    numero= int(input('Digite um número-->'))
    soma= soma + numero

for c in range(0,10):
    print(c+1)

for c in range(10,0,-1):
    os.system('cls')
    print(c+1)
    time.sleep(1)
    print('Feliz ano 2026')


    texto ='esta é um teste de string'

    for c in range(0,len(texto)):
        if texto[c]== 'é':
            print(texto[c])