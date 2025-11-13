import os   # importa a bibiloteca OS
import statistics
os.system('cls') #Limpa o ecrã

aluno = list()
aluno.append('Rui')
aluno.append('20')
print(aluno)

outro_aluno= list()
outro_aluno.append(aluno)
print(outro_aluno)

aluno.append('Ana')
aluno.append('14')
outro_aluno.append(aluno)
print(outro_aluno)

outro_aluno2= list()
outro_aluno2.append(aluno[:])
print(outro_aluno2)

aluno.append('Ema')
aluno.append('15')
outro_aluno2.append(aluno[:])
print(outro_aluno2)