'''
Crie um programa que leia vários
números inteiros e que termine apenas
quando o utilizador digitar a opção
para parar. No final mostre quantos
números o utilizador inseriu, qual a
soma entre eles e qual o maior e menor
número inserido.


'''



import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

count=0
soma=0

while True:
    
    numero= int(input(' Insira um número Inteiro, 0 se quiser parar--> ')) # pede para inserir um número
    if numero==0: #Se o número for 0, sai do ciclo
        break #condição para sair do ciclo
    else:
        
        if count==0: 
            menor = maior = numero
        else:
            if numero< menor:
                menor=numero
            elif numero>maior:
                maior=numero
        count +=1
        soma +=numero

   
    

print(f'Inseriu {count} números inteiros')
print(f'A soma dos números inseridos é = {soma}')
print(f'O número minimo é = {menor}')
print(f'A número máximo é = {maior}')

