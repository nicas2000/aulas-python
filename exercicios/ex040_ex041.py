'''
40
Crie uma classe chamada Livro que tenha
dois atributos: titulo e autor.
Instancie três objeto dessa classe e
imprima os valores dos atributos.

41
Adicione um método à classe desenvolvida
no exercício anterior Livro que imprime
uma descrição do livro no formato:
“O livro com o titulo X foi escrito pelo autor Y".

'''



class Livro:
    import os   # importa a bibiloteca OS
    os.system('cls')
    def __init__(self,titulo,autor):
         self.titulo=titulo
         self.autor=autor

    def mostra(self):
         print(f'o Livro com o titulo: {self.titulo}, foi escrito pelo autor: {self.autor}')


livro1=Livro('O Sol','Ema')
livro2=Livro('A Lua', 'Rui')
livro3=Livro('A Terra', 'Ana')

       
livro1.mostra() 
livro2.mostra() 
livro3.mostra()  