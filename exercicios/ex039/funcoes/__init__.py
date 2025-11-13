





def tabuada():
    from utils import limpa, ler_int
    limpa()
    try:
        num= ler_int("Escolheste a opção Tabuada, Qual é o número: ")
    except:
        print('Ups algo correu mal')
    else:

        print(f"----    TABUADA DO {num}    ----")
        for c in range(0,10):
            print (f' {num} * {c+1} = {num*(c+1)}')
       
    finally:
        print('Calcúlo terminado')



def calculadora ():
    from utils import limpa
    limpa()
    try:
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

    except ZeroDivisionError():
        print('Divisão por zero ')

    except:
        print('Ups algo correu mal')

    


def numeros_pares():
   from utils import limpa, ler_int
   limpa()

   try:
    print("Escolheste a opção Numero Par")
    par=ler_int('digite um número --> ')
   
    if((par % 2) ==0):
        print("O número é par")
    else:
        print("O número é impar")
   except:
       print('Ups, Algo correu mal')
    

