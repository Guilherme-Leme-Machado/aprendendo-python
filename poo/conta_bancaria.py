class ContaBancaria: # Classe para representar uma conta bancária.

    def __init__(self, titular, saldo): # Método construtor para guardar os atributos da conta.

        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor_deposito): # Procedimento para realizar um deposito, onde o valor do deposito é passado como parametro.

        self.saldo += valor_deposito
        print(f"Deposito de R${valor_deposito:.2f} foi realizado com sucesso")

    def sacar(self, valor_saque): # Procedimento para realizar um saque, onde o valor do saque é passado como parametro.
        
        if self.saldo >= valor_saque:
            self.saldo -= valor_saque
            print(f"Saque de R${valor_saque:.2f} foi realizado com sucesso")
        else:
            print("Saldo Insuficiente")

    def transferir(self, conta, valor_transferir): # Procedimento para realizar uma transferencia, onde a conta para qual o valor será transferido e o valor da transferencia são passados como parametros.

        if self.saldo >= valor_transferir:
            self.sacar(valor_transferir)
            conta.depositar(valor_transferir)
            print(f"Transferencia Realizada")
        else:
            print("Saldo Insuficiente")

    def mostrar_saldo(self): # Procedimento para mostrar o saldo da conta.

        print(f"Seu saldo em conta é de: R${self.saldo:.2f}")

    def mostrar_info(self): # Procedimento para mostrar as informações da conta.
        
        print(f"Olá {self.titular}, Seja Bem Vindo")

# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()