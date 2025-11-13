'''
programa que pergunte a quantidade de km percorridos por um
carro alugado e quantidade de dias que foi alugado. Apresente o total a pagar
sabendo que o carro custa 60€/dia e 0.456€/km.


'''
from time import sleep
import os
os.system('cls')

km_percorridos=input("Quilometros percorridos? ")
km_percorridos=float(km_percorridos)
dias=input("Dias de aluguer? ")
dias=int(dias)
custo_dia=60*dias
custo_km=0.456*km_percorridos
print('A calcular', end='', flush=True)
sleep(1)
print ('.', end='',flush=True)
sleep(1)
print ('.', end='',flush=True)
sleep(1)
print ('.',flush=True)



print("Total a pagar:", custo_dia+custo_km)
