import os
os.system('cls')

frase='Curso de Python na Castelform'

print (frase[0])#C
print (frase[9])#P
print (frase[0:5])#Curso
print (frase[-1])#m, último indice da string
print (frase[9:])#Python na Castelform
print (frase[::-1])
indice_p=frase.find('P')
print(indice_p)
print(frase[indice_p])
print(frase.count('P'))
print(frase.find("Fruta"))# não encontra e devolve -1
print(frase.find("te"))
print('curso' in frase)
print('Curso' in frase)
print(len(frase))
frase=frase.replace('Python','Java')
print(frase)
print(frase.strip())