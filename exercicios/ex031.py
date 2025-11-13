'''
Crie um simulador de crédito habitação
simples e sem taxas, que solicite o nome,
ano de nascimento, rendimentos mensais,
despesas mensais, montante do crédito e
prazo em anos, guardando tudo dentro de um
dicionário. Calcule, acrescentando ao
dicionário, a idade, o remanescente após
despesas, quanto deverá pagar mensalmente
pelo crédito e se o crédito foi aprovado
sempre que o remanescente seja superior ao
valor mensal do crédito.


'''

from datetime import date
import os   # importa a bibiloteca OS
os.system('cls')



"""Cria um simulador de crédito habitação que guarda a informação num dicionário."""

# Dados do utilizador
nome = input("Nome: ")
ano_nascimento = int(input("Ano de nascimento: "))
rendimentos_mensais = float(input("Rendimentos mensais: € "))
despesas_mensais = float(input("Despesas mensais: € "))
montante_credito = float(input("Montante do crédito: € "))
prazo_anos = int(input("Prazo em anos: "))

# Obtenção do ano atual para calcular a idade
ano_atual = date.today().year
idade = ano_atual - ano_nascimento

# Cálculo do remanescente após despesas
remanescente = rendimentos_mensais - despesas_mensais

# Cálculo da prestação mensal (assumindo juros zero para simplificação)
prestacao_mensal = montante_credito / (prazo_anos * 12)

# Verificação da aprovação do crédito
aprovado = remanescente > prestacao_mensal

# Criação e preenchimento do dicionário
dados_simulacao = {
    "nome": nome,
    "ano_nascimento": ano_nascimento,
    "rendimentos_mensais": rendimentos_mensais,
    "despesas_mensais": despesas_mensais,
    "montante_credito": montante_credito,
    "prazo_anos": prazo_anos,
    "idade": idade,
    "remanescente_mensal": remanescente,
    "prestacao_mensal": prestacao_mensal,
    "aprovado": aprovado
    }

# Imprime o dicionário para visualização
print("\n--- Detalhes da Simulação ---")
for chave, valor in dados_simulacao.items():
    print(f"{chave.replace('_', ' ').capitalize()}: {valor}")
