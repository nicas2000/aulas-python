#importação de biblioteca
import time
def calcular_area_retangular(largura,altura):
    """calcula a area de um retangulo."""
    return largura*altura

#Código Principal
largura= input("digite a lagura:  ")
largura= int (largura)
altura=input("digite a altura:  ")
altura=int (altura)

# chamada de função para calcular a area
area=calcular_area_retangular(largura,altura)

#Imprimir o resultado
time.sleep(1)
print(f"A área do retangulo é {area}")
