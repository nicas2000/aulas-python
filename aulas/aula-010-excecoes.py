import os   # importa a bibiloteca OS

os.system('cls') #Limpa o ecrã

notas=[10,10,10,10]

print(notas)
while True:

    try:
        numero= int(input('digite um número--> '))
        numero2= int(input('digite outro número--> '))
        div = numero / numero2

    except ZeroDivisionError:
        print(f'Não é possivel dividir por 0')
    except KeyboardInterrupt:
        print(f'Utilizador preferiu terminar o programa')
    except Exception as e:
        print(e)
    except:
         print(f'Ups algo deu errado')
    
    else:
        print(f'Numero digitado {numero}')
        break
    finally:
        print('Programa encerrado')
        _= input('   Enter para continuar  ')