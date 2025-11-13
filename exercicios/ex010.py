'''
Crie um programa que leia o nome
completo de uma pessoa e mostre:
✓ O nome com todas as letras maiúsculas;
✓ O nome com todas as letras minúsculas;
✓ Quantidade de letras sem espaços;
✓ Quantas letras tem o primeiro nome.
'''

import os
os.system('cls')

nome="Emanuel De Jesus Oliveira Gomes"

#colocar todas as letras em Maiusculas
print(f"Nome em Maisculas: {nome.upper()}")#imprime a string com os caracteres em Maiusculas
#colocar todas as letras em minusculas

print(f"Nome em Minusculas: {nome.lower()}")#imprime a string com os caracteres em minisculas

#Qtd de letras sem espaços
espacos=nome.count(' ')# conta o nº de espaços na string
print(f"Quantidade de letras sem espaços: {len(nome)-espacos}")#imprime o número de caracters sem espaços

#Qtd letras tem o primeiro nome
print(f"O primeiro nome: {len(nome[:nome.find(" ")])}")#conta desde o inicio até encontar o 1º espaço