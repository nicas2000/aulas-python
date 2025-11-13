'''
Crie um programa que leia uma
frase e mostre:
✓ Quantas vezes aparece a letra “a/A”;
✓ Em que posição aparece a primeira vez;
✓ Em que posição aparece a última vez.

'''
import os
os.system('cls')

frase="Portugal Football Globes: siga A gala em direto ".strip().upper()

#Qtd de Letas a
print(f"existem {frase.count('a')} ocorrencias da letra a, na String")# numero de a
#Qtd de Letras A
print(f"existem {frase.count('A')} ocorrencias da letra A, na String")# numero de A

# em que posição aparece o primeiro a
print(f"A letra a aparece a primeira vez na posição {frase.find('a')+1}")

frase_2=frase[::-1]
print(len(frase)-frase_2.find('A'))# em que posição aparece o último a


#Proposta de correção

# em que posição aparece o último a
ultima_pos=frase.rfind('A')
print(f"A letra a aparece a ultima vez na posição {ultima_pos}")