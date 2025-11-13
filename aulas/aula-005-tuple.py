
#Tuples      ("...","..."...) ou "...", "...",...  
#são imutaveis
#têm de ser iniciados
#Listas     ['...','...',....]         
#Dicionários



import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

turma=("Emanuel", "Jose", "Joaquim")
turma2= 'Emanuel','Jose','Joaquim'
turma3= input("Digite um Aluno: "), input("Digite um Aluno: "),input("Digite um Aluno: ")
print(type(turma))
print(turma3)

for c in range(len(turma3)):
    print(f'No indice {c}, tem {turma3[c]}')

for nome in turma3:
    print(sorted(nome))

for indice, nome in enumerate(turma):
    print(f'No indice {indice}, tem {nome}')




if 'Ema' in turma:
    print('Ema está na turma')
else:
    print('Ema não está na turma')

print('Nomes por ordem alfabética')

for c in sorted(turma3):
    print (c)