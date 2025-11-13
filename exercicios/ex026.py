'''
Crie um programa onde o utilizador
insira 5 números dentro de uma lista.
Os valores devem ser registados já na
posição correta [ordem crescente] e no
final mostre a lista ordenada.
Não utilizar o sort()

'''

import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã
lista=[]


for c in range(0,5): #ciclo de que vai percorrer 5 vezes o programa
    
    numero= int (input('Inseria um número--> ')) #pede um número ao utilizador
    
    if c == 0 : #se for o primeiro número adiciona no fim da lista
        lista.append(numero)
        continue
    else: # se não for percorre o seguinte código
       
        print(len(lista))
        for indice, num in enumerate(lista): # percorre os valores da lista guardando o indice
            print (f'{indice}, {num},  {numero}')
            if(numero<num): #compara se o número inserido é menor que o número da lista
                lista.insert(indice,numero) #em caso afirmativo insere o novo número na posição anterior
                break #sai do ciclo
            elif indice == len(lista)-1: #se verdadeiro o ciclo chegou ao fim
                lista.append(numero) #se chegou aqui quer dizer que o número inserido é maior que todos os anteriores
                break #sai do ciclo
            
            
    print(lista)



        
