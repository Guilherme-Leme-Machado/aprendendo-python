class Produto: # Classe para representar um produto.

    def __init__(self, nome, preco, quantidade): # Método construtor para guardar os atributos do produto, onde o nome, preco e quantidade são passados como parametros.

        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def adicionar_estoque(self, quantidade_adicionar): # Procedimento para adicionar estoque ao produto.

        self.quantidade += quantidade_adicionar

    def remover_estoque(self, quantidade_remover): # Procedimento para remover estoque do produto.

        if self.quantidade >= quantidade_remover:
            self.quantidade -= quantidade_remover
        else:
            print("Sem estoque")

    def mostrar_info(self): # Procedimento para mostrar as informações do produto.

        print(f"Produto: {self.nome}")
        print(f"Preço: {self.preco:.2f}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Preço total de {self.nome}(s): {self.preco * self.quantidade:.2f}")

# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()