import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã
from pathlib import Path


FICHEIRO=Path('aulas/notas.txt')
with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
    for linha in file:
            print(linha, end='')
