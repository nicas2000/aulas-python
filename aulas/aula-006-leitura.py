import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã
from pathlib import Path

#FICHEIRO=Path('aulas/teste.txt')
#with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
    #for linha in file:
        #print(linha)

FICHEIRO=Path('aulas/10270.log')
with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
    for linha in file:
        #if 'erro' in linha.lower():
        if '[ssl:warn]' in linha.lower():
            print(linha, end='')

FICHEIRO.rename('teste.log')