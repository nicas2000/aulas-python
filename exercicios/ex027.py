#Crie um programa que leia 5 notas de 5 alunos
#Calcule a media, a maior e a menor nota
#No final guarde toda a informação num ficheiro TXT

#Crie um outro programa que leia esse ficheiro TXT

import os   # importa a bibiloteca OS
import statistics
os.system('cls') #Limpa o ecrã
from pathlib import Path
'''
notas=[]

for c in range(0,5):
    notas.append(float(input(f'Insere a {c+1} nota--> ')))
    
print(notas) 


for c in (0,len(notas)-1):
    
    if c==0: 
        menor = maior = notas[c]
    else:
        flush=True
        if notas[c] < menor:
            menor=notas[c]
        if notas[c] > maior:
            maior=notas[c]
'''

'''

menor=min(notas)
maior=max(notas)
media= statistics.mean(notas)
#media=sum(notas)/len(notas)
print(media)
print(maior)
print(menor)
FICHEIRO=Path('aulas/notas.txt')
with FICHEIRO.open('w', encoding='utf-8', errors='ignore') as file:
    for c in range(0, len(notas)):
         file.write(f'Nota {c+1} --> {notas[c]}\n')
    file.write(f'Media das Notas -- {media}\n')
    file.write(f'A maior nota -- {maior}\n')
    file.write(f'A menor nota -- {menor}\n')
'''
caminho=Path(r'notas.txt')
with caminho.open('w', encoding='utf-8', errors='ignore') as file:
    for c in range (0,5):
        file.write('-----------------\n')
        nome=input('Nome do Aluno: ')
        file.write(f'{nome}:\n')
        file.write('Notas: \n')

        notas=list()
        for i in range (0,5):
            nota=float(input(f'Insere a {i+1} nota--> '))
            file.write(f'{nota:.2} |')
            
            notas.append(nota)
            menor=min(notas)
            maior=max(notas)
            media= statistics.mean(notas)
        file.write(f'\nMedia: {media:.2} | Max: {maior:.2} | Min: {menor:.2}\n')
