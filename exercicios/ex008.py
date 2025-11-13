'''
programa que leia 5 notas introduzidas pelo
utilizador e que calcule a média aritmética entre eles.


'''
import time


nota_1=float(input("Introduz a primeira nota -->"))
nota_2=float(input("Introduz a segunda nota -->"))
nota_3=float(input("Introduz a terceira nota -->"))
nota_4=float(input("Introduz a quarta nota -->"))
nota_5=float(input("Introduz a quinta nota -->"))

print("A calcular média", end='', flush=True)
time.sleep(1)
print ('.', end='',flush=True)
time.sleep(1)
print ('.', end='',flush=True)
time.sleep(1)
print ('.',flush=True)


media=(nota_1+nota_2+nota_3+nota_4+nota_5)/5

print("A média é:",media,"valores")
