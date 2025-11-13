''''
Crie um programa que leia um número de
0 a 20 introduzido pelo utilizador.
Depois deverá mostrar por extenso o
número introduzido.

'''



import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

numero= int(input ('Insira um número entre 0 e 10--> '))

numeros=('zero','um','dois','três','quatro','cinco',
         'seis','sete','oito','nove','dez','onze','doze','treze','catorze','quinze','desazeis',
         'dezate','dezoito','dezanove', 'vinte')

print(f'{numeros[numero]}')
print(numeros[int(input ('Insira um número entre 0 e 10--> '))])