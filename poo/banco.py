class Conta: # Crio uma classe conta para guardar os dados da conta

    def __init__(self, numero, titular, saldo): # Metodo construtor para guardar numero da conta titular e saldo
        
        self.numero = numero # int
        self.titular = titular # String
        self.saldo = saldo # Float

class Banco: # Crio uma classe banco para receber como herança a classe Conta e realizar metodos dentro da classe

    def __init__(self): # Metodo construtor para guardar uma lista vazia
        
        self.contas = [] # Lista

    def criar_conta(self, conta): # Procedimento que cria a conta recebendo como parametro as contas da classe Conta e adicionando a lista vazia

        self.contas.append(conta)
        print("Conta criada com sucesso")

    def listar_contas(self): # Procedimento que mostra todas as contas criadas

        if self.contas:
            for conta in self.contas:
                print(f"Conta numero: {conta.numero}")
                print(f"Titular: {conta.titular}")
        else:
            print("Não tem nenhuma conta criada")
    
    def transferir_dinheiro(self, origem, destino, valor): # transfere dinheiro entre contas recebendo como parametro a conta origem a conta destino e o valor a ser transferido

        if origem in self.contas and destino in self.contas:
            if origem.saldo >= valor:
                origem.saldo -= valor
                destino.saldo += valor
                print("Tranferido com sucesso")
            else:
                print("Saldo insuficiente")
        else:
            print("Contas não encontradas")

    def buscar_conta(self, numero): # Procedimento para buscar a conta pelo numero recebendo como parametro o propio numero

        for conta in self.contas:

            if conta.numero == numero:
                print(f"Conta numero: {conta.numero}")
                print(f"Titular: {conta.titular}")
                return
        
        else:
            print("Conta não encontrada")

    def mostrar_saldo(self, numero): # Procedimento para mostrar saldo da conta recebendo o numero da conta como parametro
       
        for conta in self.contas:
            if conta.numero == numero:
                print(f"Saldo em conta de {conta.titular}: {conta.saldo}")
                return
        
        else:
            print("Numero invalido")
    
def main(): # Procedimento principal para executar o script

    # Insira os metodos aqui

# main()