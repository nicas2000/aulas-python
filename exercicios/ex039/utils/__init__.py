def limpa():
    import os   # importa a bibiloteca OS
    import statistics
    try:
        os.system('cls')
    except:
        pass


def ler_int(prompt):
    while True:
        try:
            return int(input(prompt))
            break
        except TypeError:
            print('número invalido')
           
        except:
            print('Algo correu mal')
            
