import os   # importa a bibiloteca OS
import statistics
os.system('cls')
'''
alunos =  list()
dados = []

for c in range(0,3):
    nome= input('Digite Nome: ')
    media= float (input(' digite a média: '))
    dados.append(nome)
    dados.append(media)
    #alunos.append(dados) - com esta opção vai adicionar mais a frente em dados.clear() vai apagar
    alunos.append(dados[:])
    dados.clear()

print(alunos)
'''
num1=[0,1,2]
num2=[3,4,5]
num3=[6,7,8]
dado=[]
numeros = list()
#numeros.append(num1)
#numeros.append(num2)
#numeros.append(num3)

num = list()

for c in range (0,3):
    for i in range(0,3):
        numero= int (input(' Digite um número: '))
        num.append(numero)
    numeros.append(num[:])
    num.clear()


print(numeros)
'''
for linha in range (0,3):
    for coluna in range(0,3):
        print(numeros[linha][coluna], end='')

    print()
    '''