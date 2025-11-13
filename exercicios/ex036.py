'''
Desenvolva um programa que permita ao utilizador
calcular o seu Índice de Massa Corporal (IMC). O
programa deve solicitar ao utilizador a sua altura e
o seu peso. De seguida, utilizando uma função, deve
calcular o IMC e o programa deve exibir uma mensagem
com base no valor do IMC calculado.
● IMC abaixo de 18,5: Abaixo do peso
● IMC entre 18,5 e 24,9: Peso normal
● IMC entre 25,0 e 29,9: Sobrepeso
● IMC entre 30,0 e 34,9: Obesidade grau 1
● IMC entre 35,0 e 39,9: Obesidade grau 2
● IMC acima de 40,0: Obesidade grau 3 (obesidade mórbida)


'''
import time # importa a bibiloteca time
import os   # importa a bibiloteca OS
def limpa_ecra():
    os.system('cls')

limpa_ecra()

#Apresenta um titulo
print('############################################')
print('      Calculadora de Índice Corporal        ')
print('############################################\n')

def apresenta(imc):
    if imc< 18.5: # se o valor de imc menor 
        return f'O seu IMC: {round(imc,1)}, indica que se encontra abaixo do peso' # imprime o resultado do valor calculado, com a mensagem do resptivo nivél
    elif imc>= 18.5 and imc<25:# se o valor de imc está entre
        return f'O seu IMC: {round(imc,1)}, indica que se encontra com peso normal'# imprime o resultado do valor calculado, com a mensagem do resptivo nivél
    elif imc>= 25 and imc< 30:# se o valor de imc está entre
        return f'O seu IMC: {round(imc,1)}, indica que se encontra com sobrepeso'# imprime o resultado do valor calculado, com a mensagem do resptivo nivél
    elif imc>= 30 and imc< 35:# se o valor de imc está entre
        return f'O seu IMC: {round(imc,1)}, indica que se encontra com obesidade de grau 1'# imprime o resultado do valor calculado, com a mensagem do resptivo nivél
    elif imc>= 35 and imc< 40:# se o valor de imc está entre
        return f'O seu IMC: {round(imc,1)}, indica que se encontra com obesidade de grau 2'# imprime o resultado do valor calculado, com a mensagem do resptivo nivél
    elif imc>= 40:# se o valor de imc superior
        return f'O seu IMC: {round(imc,1)}, indica que se encontra com obesidade de grau 3 (obesidade mórbida)'# imprime o resultado do valor calculado, com a mensagem do resptivo nivél


def calcular_imc(alt, pes):
    #Apresenta animação, simula o processamento de um cálculo
    print("A calcular Indice de Massa Corporal", end='', flush=True)
    time.sleep(1)
    print ('.', end='',flush=True)
    time.sleep(1)
    print ('.', end='',flush=True)
    time.sleep(1)
    print ('.',flush=True)
    imc = peso /(altura*altura) # guarda na variavél imc o valor calculado
    print(apresenta(imc))


altura= float (input('Introduza a sua altura: '))# lê um número float referente à alturaa
peso=float    (input('Introduza o seu peso: '))# lê um número float refrente ao peso
imc=0
calcular_imc(altura,peso)



