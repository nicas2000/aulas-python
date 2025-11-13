'''

Crie um código em Python que teste se o
site da Castleform está acessível a
partir do seu computador.


'''

import urllib
import urllib.request

import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

site=str(input('Insira o site: '))
try:
    site1=urllib.request.urlopen(site)
except urllib.request.URLError:
    print('O Site não está acessível no momento')
else:
    print('Consegui abrir o site com sucesso!')
finally:
    print('Programa encerrado')
