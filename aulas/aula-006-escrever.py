
#para criar ou ler num determinado ficheiro é necessário:
#1º - criar uma variavel do caminho do ficheiro
#from pathlib import Path
 #   Caminho absoluto
#        ex: C:\Users\PTL14614\Downloads\Python\aulas-python\aulas\aula-006-escrever.py
 #   Caminho relativo
 #       aulas\aula-006-escrever.py

import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

from pathlib import Path

#1º - criar uma variavel do caminho do ficheiro
FICHEIRO=Path('aulas/teste.txt')
#ou ficheiro=Path(r'aulas\teste.txt')
#2º - Utilizar o bloco with para abrir, realizar operações e fechar o ficheiro automaticamente
#open(modo de abertura, encoding, o que fazer em caso de erro)
#Modo de abertura:
#   Read/Leitura - 'r'
#   Write/escrita - 'w'
#   append/anexa/escreve no final - 'a'
with FICHEIRO.open('w', encoding='utf-8', errors='ignore') as file:
    file.write('Olá Mundo.')
