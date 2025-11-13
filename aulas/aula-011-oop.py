class Pessoa:
    import os   # importa a bibiloteca OS
    os.system('cls')

    def __init__(self, nome, idade, profissao):
        self.nome= nome
        self.idade= idade
        self.profissao=profissao

    def mostra_dados(self):
        print(f'{self.nome}, {self.idade}, {self.profissao}')


nova_pessoa= Pessoa('Ema',40,'formando')
nova_pessoa2= Pessoa('Rui',30,'Atleta')

print(nova_pessoa.nome)

nova_pessoa.mostra_dados()