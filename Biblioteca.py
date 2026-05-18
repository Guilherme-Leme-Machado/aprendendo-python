class Livro: # Crio uma classe Livro com dois metodos, um que guarda livros e o outro que mostra as informações dos livros

    def __init__(self, titulo, autor): # Metodo construtor que recebe como parametro o titulo do livro e o autor e guarda tambem se ele esta disponivel

        self.titulo = titulo # String
        self.autor = autor # String
        self.disponivel = True

class Biblioteca: # Crio uma classe biblioteca para adicionar os livros da classe Livro e alterar atributos da classe atraves de metodos

    def __init__(self): # Metodo construtor da classe guardando uma lista vazia
        
        self.livros = [] # Lista

    def adicionar_livro(self, livro): # Procedimento que adiciona os livros na lista vazia 

        self.livros.append(livro)
        print(f"\nLivro: {livro.titulo} Adicionado com Sucesso")

    def emprestar_livro(self, titulo): # Procedimento que empresta os livros da lista tornando o atributo disponivel em False recebendo como parametro o titulo do livro

        for livro in self.livros:
            
            if livro.titulo == titulo:
                if livro.disponivel == True:
                    livro.disponivel = False
                    print(f"\nLivro {titulo} Emprestado")
                    return
                else:
                    print("\nLivro ja esta emprestado")
                    return
        
        else:
            print("\nTitulo não encontrado")
    
    def devolver_livro(self, titulo): # Procedimento para devolver o livro tornando o atributo disponivel em True recebendo como parametro o titulo do livro

        for livro in self.livros:

            if livro.titulo == titulo:
                if livro.disponivel == False:
                    livro.disponivel = True
                    print(f"\nLivro {titulo} Devolvido")
                    return
                else:
                    print(f"\nEste livro ja esta disponivel")
                    return
        
        else:
            print("\nTitulo não encontrado")
    
    def listar_disponiveis(self): # Procedimento que lista todos os livros disponiveis dentro da lista

        for livro in self.livros:

            if livro.disponivel == True:
                print(f"\nLivro: {livro.titulo} Disponivel")

    def mostrar_info(self): # Procedimento que mostra todos os livros da lista exibindo o titulo e o autor do livro

        for livro in self.livros:
            
            print(f"\nLivro: {livro.titulo}")
            print(f"Autor: {livro.autor}")

def main(): # Procedimento principal para executar o script

    # Insira os metodos aqui

# main()