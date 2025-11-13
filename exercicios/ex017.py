'''
Crie o seguinte menu:
--- Calculadora ---
[ 1 ] – Tabuada
[ 2 ] – Calculadora
[ 3 ] – Números Pares
[ 4 ] – Sair
Mediante a opção solicitada o sistema
deve executar a ação do menu.

'''

import time # importa a bibiloteca time
import os # importa a bibiloteca OS
os.system('cls') # limpa o terminal

print("--- Calculadora ---")
print("[ 1 ] – Tabuada")
print("[ 2 ] – Calculadora")
print("[ 3 ] – Numeros Pares")
print("[ 4 ] – Sair")
opcao= int(input('--> '))
if opcao==1:
   os.system('cls')
   numero=int(input("Escolheste a opção Tabuada, Qual é o número: "))
   print(f"----    TABUADA DO {numero}    ----")
   print (f' {numero} * 1 = {numero*1}')
   print (f' {numero} * 2 = {numero*2}')
   print (f' {numero} * 3 = {numero*3}')
   print (f' {numero} * 4 = {numero*4}')
   print (f' {numero} * 5 = {numero*5}')
   print (f' {numero} * 6 = {numero*6}')
   print (f' {numero} * 7 = {numero*7}')
   print (f' {numero} * 8 = {numero*8}')
   print (f' {numero} * 9 = {numero*9}')
   print (f' {numero} * 10 = {numero*10}')
   

    
elif opcao==2:
    os.system('cls')
    print("Escolheste a opção Calculadora")
    expressao= input('-->')
    indice_mais=expressao.find('+')
    indice_menos=expressao.find('-')
    indice_multiplicar=expressao.find('*')
    indice_dividir=expressao.find('/')
    if indice_mais!= -1:
        num1= int(expressao[:indice_mais])
        num2= int(expressao[indice_mais+1:])
        print(num1+num2)
    elif indice_menos!= -1:
        num1= int(expressao[:indice_menos])
        num2= int(expressao[indice_menos+1:])
        print(num1-num2)
    elif indice_multiplicar!= -1:
        num1= int(expressao[:indice_multiplicar])
        num2= int(expressao[indice_multiplicar+1:])
        print(num1*num2)
    elif indice_dividir!= -1:
        num1= int(expressao[:indice_dividir])
        num2= int(expressao[indice_dividir+1:])
        if(num2==0):
            print("Erro na divisão")
        else:
            print(num1/num2)

    '''num1= int (input('digite um número --> '))
    num2=int (input('digite outro número --> '))
    operador=input('digite o operador --> ')
    print("A calcular", end='', flush=True)
    time.sleep(1)
    print ('.', end='',flush=True)
    time.sleep(1)
    print ('.', end='',flush=True)
    time.sleep(1)
    print ('.',flush=True)
    if operador == '+':
        print(f'Resultado {num1} {operador} {num2} = {num1+num2}')
    elif operador =='-':
        print(f'Resultado {num1} {operador} {num2} = {num1-num2}')
    elif operador =='*':
        print(f'Resultado {num1} {operador} {num2} = {num1*num2}')
    elif operador =='/':
        if(num1 == 0 or num2 == 0):
            print(' Divisão não possivél')
        else:
            print(f'Resultado {num1} {operador} {num2} = {num1/num2}')
    else:
        print('Operador não reconhecido')
'''


elif opcao==3:
    print("Escolheste a opção Numero Par")
    par=int(input('digite um número --> '))
    if((par % 2) ==0):
        print("O número é par")
    else:
        print("O número é impar")

elif opcao==4:
    print("Escolheste a opção Sair")
else:
    print("Escolheste a opção errada")