'''

Crie um programa com um tuple com os 20
primeiros classificados do Campeonato
Espanhol de Futebol. Depois mostre:
a) Os primeiros 5 classificados.
b) Os últimos 4 classificados.
c) Uma lista com as equipas por ordem alfabética.
d) A posição da equipa Las Palmas.


'''

import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

Equipas=('Real Madrid','Barcelona','Vila Real','Atletico Madrid','Betis',
         'Espanhol','Elche','Ath. Bilbao','Sevilha','Alaves','Rayo','Getafe',
         'Osasuna','Valencia','Levante','Mallorca','Celta','Real Sociedade','Oviedo','Girona')

print('Primeiros 5 classificados\n')
for indice, nome in enumerate(Equipas[:5]):
    print(f'{indice+1}º - {nome}')

print('\nÚltimos 4 Classificados\n')
for indice, nome in enumerate(Equipas[16:]):
    print(f'\t{indice+17}º - {nome}')



TAM=len(Equipas)
for indice, nome in enumerate(Equipas):
    if indice >= TAM-4 :
        print(f'\t{indice+1}º - {nome}')
    else:
        continue #passa para a proxima iteração


#print(f'{Equipas[:5]}')

print('\nEquipas Ordenadas\n')
for c in sorted(Equipas):
    print (c)


print('\nPosição da equipa Las Palmas\n')
esta_la=False
for indice, nome in enumerate(Equipas):
    if 'Las Palmas' in nome:
        esta_la=True
        print(f'Las Palmas está na posição {indice+1}')
        break

if not esta_la:
    print(f'Las Palmas não encontrado')

    