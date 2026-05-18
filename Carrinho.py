class Produto: # Classe para representar um produto no carrinho de compras
    
    def __init__(self, nome, preco, quantidade): # Método construtor para guardar atributos do produto
        
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
    
class Carrinho: # Classe para representar o carrinho de compras, onde os produtos serão adicionados, removidos e calculados

    def __init__(self): # Método construtor para criar um carrinho vazio, onde os produtos serão adicionados posteriormente
        
        self.carrinho = []

    def adicionar_produto(self, produto): # Procedimento para adicionar um produto ao carrinho, onde o produto é passado como parametro

        self.carrinho.append(produto)
        print("Produto adicionado")
    
    def remover_produto(self, produto): # Procedimento para remover um produto do carrinho, onde o produto é passado como parametro

        for item in self.carrinho:
            if item.nome == produto.nome:
                self.carrinho.remove(produto)
                print("Produto Removido")
                return
            else:
                print("Produto não encontrado")
     
    def calcular_total(self): # Procedimento para calcular o valor total do carrinho.

        total = 0

        if self.carrinho != []:
            for produto in self.carrinho:
                total += (produto.preco * produto.quantidade)
            print(f"\nPreço total: {total}")
        else:
            print("Carrinho esta vazio")
    
    def mostrar_info(self): # Procedimento para mostrar as informações dos produtos que estão no carrinho.

        for produto in self.carrinho:
            print(f"\nProduto: {produto.nome}")
            print(f"Preço: {produto.preco}")
            print(f"Quantidade: {produto.quantidade}")

# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()