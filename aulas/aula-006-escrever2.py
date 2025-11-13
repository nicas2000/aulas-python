import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã
from pathlib import Path

FICHEIRO=Path('aulas/teste.txt')
with FICHEIRO.open('w', encoding='utf-8', errors='ignore') as file:
 file.write('Olá Turma.')

 