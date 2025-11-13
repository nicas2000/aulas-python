'''

Com recurso às novas técnicas de
desenvolvimento aprendidas, crie:
--- Calculadora ---
[ 1 ] – Tabuada
[ 2 ] – Calculadora
[ 3 ] – Números Pares
[ 4 ] – Sair
Mediante a opção solicitada o sistema
deve executar a ação do menu.




'''


from cabecalho import menu
from utils import ler_int
import funcoes

def main():
   
    while True:
        menu()
        try:
            op= ler_int('Selecione a opção desejada -->')
        except ValueError:
            print('Ups algo deu errado')
        else:
            if op == 1:
                funcoes.tabuada()
            elif op == 2:
                funcoes.calculadora()
            elif op== 3:
                funcoes.numeros_pares()
            elif op == 4:
                break
            else:
                print('opção errada')

        _= input('   Enter para continuar  ')
        
        


if __name__ == '__main__':
    main()