'''
Faça um programa que leia uma frase
qualquer e diga se é um palíndromo,
desconsiderando os espaços.
Ex: Anotaram a data da maratona


'''
import time                                    # importa a bibiloteca time
import os                                      # importa a bibiloteca OS

os.system('cls')                               # limpa o terminbal


texto ='Anotaram a data da maratona'.lower()    # converte todos os carateres para minusculas
texto=texto.replace(' ','')                     # elimina os espaços
print(texto)
texto2=texto[len(texto)::-1]                    #copia a frase de trás para a frente
print(texto2)

if(texto==texto2):
    print('A frase é um palíndromo')
else:
     print('A frase não é um palíndromo')

flag=True

for c in range(0,len(texto)):
        if texto[c]!=texto[len(texto)-1-c]:      # compara caracter a caracter se encontar algum diferente sai
            flag=False
            break

if flag:
   print('A frase é um palíndromo')
   
    
else:
   print('A frase não é um palíndromo')
            