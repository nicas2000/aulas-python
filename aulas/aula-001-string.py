
#concataneção
#interpoloação com o metodo format
import os
os.system('cls')

nome="Emanuel"
idade=49
peso=80.8

#concataneção
print("O nome é", nome, " a idade é", idade,"o peso é",peso)

#interpoloação com o metodo format
print("O nome é {}, a idade é {}, o peso é{} ".format(nome,idade,peso))

#interpoloação com o f-Strings
print(f"O nome é {nome}, a idade é {idade}, o peso é {peso}")

#format float
print("O nome é {}, a idade é {}, o peso é {:.2f}".format(nome,idade,peso))

#
print(f"O nome é {nome:<10}, a idade é {idade}, o peso é{peso}")
print(f"O nome é {nome:x<10}, a idade é {idade}, o peso é{peso}")
