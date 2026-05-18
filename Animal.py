class Animal: # Classe que cria um animal e emite o som dele

    def __init__(self, nome): # Metodo construtor para guardar o nome do animal

        self.nome = nome # String

    def emitir_som(self, animal): # Procedimento para emitir o som do animal se for cachorro ou gato

        if animal.nome == "Cachorro":
            print("AU AU")
        elif animal.nome == "Gato":
            print("MIAU")
        else:
            print("Animal Desconhecido")

    def mostrar_info(self): # Procedimento para exibir o nome do animal

        print(self.nome)

def main(): # Procedimento principal para executar o script
    
    # Insira os metodos aqui

# main()