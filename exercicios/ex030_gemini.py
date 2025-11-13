import random

def gerar_chave_euromilhoes():
    """
    Gera uma única chave do Euromilhões.
    
    A chave é composta por:
    - 5 números únicos de 1 a 50.
    - 2 estrelas únicas de 1 a 12.
    
    Retorna: Uma lista contendo duas listas: [[Números], [Estrelas]].
    """
    
    # 1. Sortear 5 números únicos de 1 a 50
    # random.sample é a melhor função, pois garante a não repetição.
    numeros = random.sample(range(1, 51), 5)
    
    # 2. Sortear 2 estrelas únicas de 1 a 12
    estrelas = random.sample(range(1, 13), 2)
    
    # É boa prática ordenar os números e estrelas para melhor visualização
    numeros.sort()
    estrelas.sort()
    
    # Lista composta: [[Números], [Estrelas]]
    return [numeros, estrelas]

def gerar_palpites():
    """
    Função principal que pede o número de chaves e as gera.
    """
    
    print("--- Gerador de Palpites do Euromilhões ---")
    
    while True:
        try:
            num_chaves = int(input("Quantas chaves de Euromilhões deseja gerar? "))
            if num_chaves <= 0:
                print("⚠️ Por favor, introduza um número inteiro positivo.")
            else:
                break
        except ValueError:
            print("❌ Entrada inválida. Por favor, introduza um número.")

    todas_as_chaves = []
    
    for i in range(num_chaves):
        chave = gerar_chave_euromilhoes()
        todas_as_chaves.append(chave)
        
        # Formatação e impressão da chave
        numeros = chave[0]
        estrelas = chave[1]
        
        print(f"\n🔑 Chave {i + 1}:")
        print(f"   🔢 Números: {numeros}")
        print(f"   ⭐ Estrelas: {estrelas}")

    print("\n--- Geração Concluída ---")
    
    # A lista composta final é guardada na variável 'todas_as_chaves'
    # Esta lista contém todas as chaves geradas.
    # Exemplo: [[[5, 12, 23, 34, 45], [1, 7]], [[...], [...]]]
    print(f"Total de {len(todas_as_chaves)} chaves geradas e armazenadas numa lista composta.")
    # return todas_as_chaves # Pode descomentar se quiser usar a lista em outras partes do código

if __name__ == "__main__":
    gerar_palpites()