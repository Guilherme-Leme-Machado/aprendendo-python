class Livro: # Classe para representar um livro.

    def __init__(self, titulo, autor, paginas): # Método construtor para guardar os atributos do livro, onde o titulo, autor e quantidade de paginas são passados como parametros.

        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def mostrar_info(self): # Procedimento para mostrar as informações do livro.

        print(f"Titulo do livro: {self.titulo}")
        print(f"Autor do livro: {self.autor}")
        print(f"Quantidade de páginas do livro: {self.paginas}")

    def livro_grande(self): # Procedimento para verificar se o livro é grande ou pequeno para leitura.

        if self.paginas > 300:
            print(f"{self.titulo} é grande para leitura")
        else:
            print(f"{self.titulo} é pequeno para leitura")
        
# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()