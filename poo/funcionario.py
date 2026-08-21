class Funcionario: # Classe para representar um funcionário.

    def __init__(self, nome, salario): # Método construtor para guardar os atributos do funcionário.

        self.nome = nome
        self.salario = salario

    def aumentar_salario(self, aumento): # Procedimento para aumentar o salário do funcionário, onde o valor do aumento é passado como parametro.
        
        self.salario += (self.salario * (aumento / 100))

    def mostrar_salario(self): # Procedimento para mostrar o salário do funcionário.

        print(f"Seu salário no momento é de R${self.salario:.2f}")

    def mostrar_info(self): # Procedimento para mostrar as informações do funcionário.

        print(f"Nome: {self.nome}")

# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()