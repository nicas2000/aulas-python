'''
Desenvolva um programa em Python que permita ao
utilizador gerir os livros da sua estante. O programa
deve permitir:
● Adicionar livros indicando título e autor.
● Marcar livros como lidos ou não lidos.
● Mostrar todos os livros registados.
● Mostrar apenas os livros lidos.
● Mostrar apenas os livros não lidos.
● Alterar o estado de leitura de um livro.
Os dados devem ser guardados num ficheiro .txt, para que
permaneçam guardados mesmo depois de fechar o programa.


'''

from pathlib import Path
import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

limpa_ecra()




estante={}
livros={}
livro=[]
FICHEIRO=Path('aulas/Estante.txt')
c=0
with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
    for linha in file:
       c+=1
       livro.append(linha)
      # estante[f'livro {c}'] = linha
       


#print(estante)

for chave, valor in estante.items():
    print(f'chave: {chave}, valor: {valor}')
    

print(livros)

for linha in livro:
    print(linha)

def menu():
    print('################    MENU   ####################')
    print('1 - Adicionar livros indicando título e autor.')
    print('2 - Mostrar todos os livros registados.')
    print('3 - Mostrar apenas os livros lidos.')
    print('4 - Mostrar apenas os livros não lidos.')
    print('5 - Alterar o estado de leitura de um livro.')
    print('0 - Para Sair.')
    print('##############################################')
    return int(input('\n Opção --> '))




def adiciona():
    livros['titulo'] = input("Título do Livro --> ")
    livros['autor'] =input ('Autor do Livro --> ')
    livros['estado'] = input('Lido: Sim/Não  --> ')
    
    with FICHEIRO.open('a', encoding='utf-8', errors='ignore') as file:
        #file.write(f'Título: {titulo}, Autor: {autor}, Estado: {estado}\n')
        file.write(f'{livros}\n')

        


def  mostrar_registados():
   with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
    for linha in file:
       print(linha, end='')

def mostrar_lidos():
    with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
        for linha in file:
            if 'sim' in linha.lower():
                print(linha, end='')
       
  

def mostrar_nao_lidos():
    with FICHEIRO.open('r', encoding='utf-8', errors='ignore') as file:
        for linha in file:
            if 'não' in linha.lower():
                print(linha, end='')

def altera_estado():
    print()



op=menu()

while True:
    
    if op == 1:
        adiciona()
    elif op == 2:
        mostrar_registados()
    elif op == 3:
         mostrar_lidos()
    elif op == 4:
         mostrar_nao_lidos()
    elif op == 5:
        altera_estado()
    elif op ==0:
        break
    else:
        op=menu()
        continue
