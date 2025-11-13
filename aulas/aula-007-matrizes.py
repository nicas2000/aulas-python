import os   # importa a bibiloteca OS
import statistics
os.system('cls') #Limpa o ecrã
from pathlib import Path

aluno1=['Filipe', 14]
aluno2=['Rui', 17]
aluno3=['Ana', 18]
aluno4=['Ema', 13]

alunos=[['Filipe', 14],['Rui', 17],['Ana', 18],['Ema', 13]]

print(alunos[1][0])
print(alunos)
print(alunos[0])

for aluno in alunos:
    print(f'\naluno: {aluno[0]}, nota: {aluno[1]}')