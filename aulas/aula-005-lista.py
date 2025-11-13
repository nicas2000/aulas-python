'''


'''
import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã


estante=['xBox','palystation','nintendo']
print(estante)

estante.append('teste')

estante.insert(1,'Comore')
print(estante)

estante.pop(1)
print(estante)

estante.pop()
print(estante)

estante.remove('playstation')

numeros=[1,7,3,8,2,6,5,4,9]
print(sum(numeros) / len(numeros))

print(numeros.count(9))


print(numeros)

numeros.sort()
print(numeros)

numeros.sort(reverse=True)
print(numeros)

numeros[0]='Ema'

print(type(numeros))

lista_nomes=['Ema','Rui','Ana']

for indice, nome in enumerate(lista_nomes):
    print(f'No indice {indice}, tem {nome}')

lista_nomes2= list()
for c in range(0,10):
    nome=input('Digite um nome--> ')

