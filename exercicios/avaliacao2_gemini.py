import json
import os

# Nome do ficheiro onde os dados serão guardados
NOME_FICHEIRO = 'estante_de_livros.txt'

def carregar_livros():
    """Carrega a lista de livros do ficheiro .txt. Se o ficheiro não existir, retorna uma lista vazia."""
    if not os.path.exists(NOME_FICHEIRO):
        return []
    try:
        with open(NOME_FICHEIRO, 'r', encoding='utf-8') as f:
            # Carrega a lista de dicionários (livros)
            return json.load(f)
    except json.JSONDecodeError:
        # Retorna lista vazia se o ficheiro estiver corrompido ou vazio
        return []
    except Exception as e:
        print(f"Ocorreu um erro ao carregar os dados: {e}")
        return []

def guardar_livros(livros):
    """Guarda a lista de livros atualizada no ficheiro .txt."""
    try:
        with open(NOME_FICHEIRO, 'w', encoding='utf-8') as f:
            # Guarda a lista de dicionários (livros)
            json.dump(livros, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Ocorreu um erro ao guardar os dados: {e}")

def adicionar_livro(livros):
    """Adiciona um novo livro à estante."""
    titulo = input("Introduza o título do livro: ").strip()
    autor = input("Introduza o autor do livro: ").strip()

    if not titulo or not autor:
        print("\n❌ Título e autor não podem ser vazios.")
        return

    # O estado inicial é "Não Lido"
    novo_livro = {
        'titulo': titulo,
        'autor': autor,
        'lido': False
    }

    livros.append(novo_livro)
    guardar_livros(livros)
    print(f"\n✅ Livro '{titulo}' de {autor} adicionado com sucesso!")

def listar_livros(livros, filtro=None):
    """
    Mostra os livros registados.
    filtro: None (todos), True (lidos), False (não lidos).
    """
    livros_filtrados = []

    if filtro is None:
        livros_filtrados = livros
        titulo_secao = "📖 Todos os Livros na Estante"
    elif filtro is True:
        livros_filtrados = [livro for livro in livros if livro['lido']]
        titulo_secao = "✅ Livros Lidos"
    elif filtro is False:
        livros_filtrados = [livro for livro in livros if not livro['lido']]
        titulo_secao = "⏳ Livros Não Lidos"

    print("-" * 30)
    print(titulo_secao)
    print("-" * 30)

    if not livros_filtrados:
        print("Nenhum livro encontrado para este filtro.")
        return

    for i, livro in enumerate(livros_filtrados):
        # O índice (i + 1) é o número que o utilizador verá
        status = "✅ LIDO" if livro['lido'] else "⏳ NÃO LIDO"
        print(f"{i + 1}. Título: **{livro['titulo']}** | Autor: {livro['autor']} | Estado: {status}")

    print("-" * 30)

def obter_livro_por_indice(livros, mensagem="Introduza o número do livro para alterar:"):
    """Função auxiliar para obter um livro pelo índice escolhido pelo utilizador."""
    if not livros:
        print("\n🚫 A estante está vazia. Adicione um livro primeiro.")
        return None

    while True:
        try:
            listar_livros(livros)
            escolha = input(mensagem)
            indice = int(escolha) - 1 # Converte para índice de lista (0-based)

            if 0 <= indice < len(livros):
                return indice # Retorna o índice na lista original
            else:
                print("⚠️ Número inválido. Por favor, escolha um número da lista.")
        except ValueError:
            print("⚠️ Entrada inválida. Por favor, introduza um número.")
        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")
            return None

def alterar_estado_leitura(livros):
    """Permite alterar o estado de leitura (Lido/Não Lido) de um livro."""
    indice = obter_livro_por_indice(livros, "Introduza o número do livro cujo estado de leitura deseja alterar:")

    if indice is not None:
        livro = livros[indice]
        # Inverte o estado atual
        livro['lido'] = not livro['lido']
        novo_estado = "LIDO" if livro['lido'] else "NÃO LIDO"

        guardar_livros(livros)
        print(f"\n🔄 Estado de leitura do livro **{livro['titulo']}** alterado para **{novo_estado}**.")

def mostrar_menu():
    """Mostra o menu de opções."""
    print("\n" + "=" * 40)
    print("Gestor de Estante de Livros 📚")
    print("=" * 40)
    print("1. Adicionar Livro")
    print("2. Mostrar Todos os Livros")
    print("3. Mostrar Livros Lidos")
    print("4. Mostrar Livros Não Lidos")
    print("5. Alterar Estado de Leitura de um Livro")
    print("6. Sair")
    print("-" * 40)

def main():
    """Função principal do programa."""
    livros = carregar_livros()

    while True:
        mostrar_menu()
        escolha = input("Escolha uma opção (1-6): ").strip()

        if escolha == '1':
            adicionar_livro(livros)
        elif escolha == '2':
            listar_livros(livros, filtro=None)
        elif escolha == '3':
            listar_livros(livros, filtro=True)
        elif escolha == '4':
            listar_livros(livros, filtro=False)
        elif escolha == '5':
            alterar_estado_leitura(livros)
        elif escolha == '6':
            guardar_livros(livros) # Garante que os dados são guardados à saída
            print("\n👋 A sair do programa. Os seus dados foram guardados no ficheiro.")
            break
        else:
            print("\n❌ Opção inválida. Por favor, escolha uma opção entre 1 e 6.")

if __name__ == "__main__":
    main()

''' Como Funciona

    Persistência de Dados (carregar_livros e guardar_livros):

        O programa usa o módulo json do Python. Em vez de guardar apenas texto simples, o json.dump() e o json.load() permitem guardar e carregar a estrutura de dados lista de dicionários diretamente no ficheiro estante_de_livros.txt. Isso é crucial para manter a informação organizada (título, autor, estado de leitura).

        carregar_livros() verifica se o ficheiro existe e tenta carregar o conteúdo. Se for a primeira vez ou se o ficheiro estiver vazio/corrompido, inicia com uma lista vazia.

        guardar_livros(livros) reescreve o ficheiro com o estado atualizado da lista de livros sempre que uma alteração é feita.

    Estrutura de Dados:

        Cada livro é um dicionário com as chaves 'titulo', 'autor' (strings) e 'lido' (um valor booleano: True para lido, False para não lido).

        Todos os livros são armazenados numa única lista Python, que é a variável livros.

    Funcionalidades:

        Adicionar Livro (Opção 1): Cria um novo dicionário e adiciona-o à lista. O estado 'lido' é False por padrão.

        Listar Livros (Opções 2, 3, 4): A função listar_livros recebe um argumento filtro (None, True, ou False) para exibir todos, apenas os lidos, ou apenas os não lidos, respetivamente.

        Alterar Estado (Opção 5): Pede ao utilizador o número do livro a alterar. A função obter_livro_por_indice garante que a entrada do utilizador é válida. Em seguida, inverte o valor booleano da chave 'lido' do livro escolhido.
        '''