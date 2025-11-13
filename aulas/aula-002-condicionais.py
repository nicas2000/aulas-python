import os
os.system('cls')


print(4!=4)


idade=int(input("Digite a sua idade: "))

if idade>=18:
    print("Maior de idade")
elif idade>=18 and idade<=60:
    print("Adulto")
else:
    print("Menor de idade")



if idade>=18:
    print("Pode tirar a carta de condução")
elif idade>=16:
    print("Pode tirar a carta de condução, mas com autorização")
else:
    print("Não pode tirar a carta de condução")

print("Fim do Programa")


