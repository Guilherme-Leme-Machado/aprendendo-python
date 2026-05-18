class Pilha: # Classe para criar as pilhas do jogo

    def __init__(self, pilha_1, pilha_2, pilha_3): # Metodo construtor para criar as pilhas do jogo, recebendo a quantidade de palitos em cada pilha como parametro.
        
        self.pilha_1 = pilha_1 * ["|"]
        self.pilha_2 = pilha_2 * ["|"]
        self.pilha_3 = pilha_3 * ["|"]

class JogoNim: # Classe para criar o jogo do Nim.

    def __init__(self, pilhas): # Metodo construtor para criar o jogo do Nim, recebendo as pilhas criadas como parametro.
        
        self.pilhas = [pilhas.pilha_1, pilhas.pilha_2, pilhas.pilha_3]
        self.jogador = 1
    
    def escolher_pilha(self, pilha): # Procedimento para escolher a pilha que o jogador deseja retirar os palitos, recebendo a pilha escolhida como parametro.

        self.pilha = self.pilhas[pilha]

    def retirar_palito(self, quantidade): # Procedimento para retirar os palitos da pilha escolhida, recebendo a quantidade de palitos que o jogador deseja retirar como parametro.

        for pilha in range(quantidade):
            
            self.pilha.remove("|")

    def turno(self): # Procedimento para mudar o turno do jogador.

        if self.jogador == 1:
            self.jogador = 2
        else:
            self.jogador = 1

    def vitoria(self): # Funcao para verificar se algum jogador venceu.
        
        vitoria = 0

        for pilha in self.pilhas:
            
            if pilha == []:
                vitoria += 1
        
        if vitoria == len(self.pilhas):
            return True

    def mostrar(self): # Procedimento para mostrar as pilhas do jogo.

        print(f"Pilha 1: {self.pilhas[0]}")
        print(f"Pilha 2: {self.pilhas[1]}")
        print(f"Pilha 3: {self.pilhas[2]}")

def main(): # Procedimento principal para executar o script

    pilhas = Pilha(3, 5, 7)
    jogo = JogoNim(pilhas)

    print("=" * 40)
    print(f"{"=" * 11} Bem vindo ao Nim {"=" * 11}")
    print("=" * 40)

    init = True
    while init: # Loop para iniciar o jogo, onde o jogador escolhe a pilha e a quantidade de palitos que deseja retirar, além de verificar se houve vitoria ou mudar o turno do jogador.

        jogo.mostrar()

        print(f"\nVez do jogador {jogo.jogador}")
        
        definir_pilha = input("Escolha uma pilha (1/2/3): ")

        if definir_pilha.isdigit() == False: # Verificação para garantir que o jogador digite apenas numeros para escolher a pilha.
            print("Digite apenas numeros")
        elif int(definir_pilha) > 3 or int(definir_pilha) < 1: # Verificação para garantir que o jogador escolha apenas as pilhas disponiveis (1, 2 ou 3).
            print("Essas pilhas não existem")
        elif jogo.pilhas[int(definir_pilha) - 1] == []: # Verificação para garantir que o jogador escolha uma pilha que não esteja vazia.
            print("Essa pilha esta vazia")
        else: # Caso o jogador escolha uma pilha valida, o jogo prossegue para escolher a pilha e retirar os palitos.
            
            jogo.escolher_pilha(int(definir_pilha) - 1)

            while True: # Loop para garantir que o jogador escolhido retire a quantidade de palitos.

                retirar = input("Escolha quantos palitos deseja retirar: ")

                if retirar.isdigit() == False: # Verificação para garantir que o jogador digite apenas numeros para escolher a quantidade de palitos a retirar.
                    print("Digite apenas numeros")
                elif int(retirar) > len(jogo.pilha) or int(retirar) == 0: # Verificação para garantir que o jogador escolha uma quantidade de palitos que seja menor ou igual a quantidade de palitos disponiveis na pilha escolhida, e que seja maior que zero.
                    print("Digite a quantidade de palitos que tem na pilha")
                else: # Caso o jogador escolha uma quantidade de palitos valida, o jogo prossegue para retirar os palitos, e quebra o loop de retirada de palitos.
                    jogo.retirar_palito(int(retirar))
                    break
            
            if jogo.vitoria() == True: # Verifica se o jogador atual venceu, com uma condição de que todas as pilhas estejam vazias, retornando o procedimento principal.
                print(f"\nFim de jogo\nO Jogador {jogo.jogador} venceu")
                return
            else: # Caso o jogador atual não tenha vencido, o jogo prossegue para mudar o turno do jogador.
                jogo.turno()

main()