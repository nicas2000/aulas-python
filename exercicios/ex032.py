'''

Crie um programa que tenha uma função
chamada area() que receba as dimensões
de um terreno e mostre a área do
terreno.

'''





import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

limpa_ecra()

def area(num1, num2):
    print(f'A area do terreno é = {num1*num2:.2f}m2')


comprimento=float (input('Insira a comprimento do terreno-->'))

largura=float (input('Insira a largura do terreno-->'))

area(comprimento, largura)