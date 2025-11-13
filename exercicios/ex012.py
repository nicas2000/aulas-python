'''
Crie um programa que leia o primeiro e
último nome de uma pessoa e exiba as
mensagens:
1. “Olá nome, o seu registo está
completo.”
2. “O seu email é p.ultimo@empresa.pt”
Ex email:
Alfredo Xavier
a.xavier@empresa.pt

'''

import os
os.system('cls')

nome=input("Escreva o primeiro e último nome: ").strip().lower()
print(f"Olá {nome.capitalize()}, o seu registo está completo." )

ultimo_nome=nome[nome.find(" ")+1:]# guarda os caracteres desde o espaço até ao fim
print(ultimo_nome)
ultimo_nome=ultimo_nome.lower()
print(ultimo_nome)
letra=nome[0].lower()
print(letra)
email=letra+"."+ultimo_nome+"@empresa.pt"
print(email)
