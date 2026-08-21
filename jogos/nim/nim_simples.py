def pilhas(): # Função para criar as pilhas do jogo, cada pilha é representada por uma lista de palitos "|".
    
    pilha_1 = ["|"] * 3
    pilha_2 = ["|"] * 5
    pilha_3 = ["|"] * 7

    return pilha_1, pilha_2, pilha_3

pilhas = pilhas() # Criando uma variavel para armazenar as pilhas do jogo.

def main(pilhas): # Procedimento principal do jogo, recebe as pilhas como parametro e controla o fluxo do jogo.
    
    print("=================================================================")
    print("======================Bem Vindo ao jogo Nim======================")
    print("=================================================================\n")

    jogador = 1 # Variavel para controlar a vez de cada jogador, inicia com o jogador 1.

    jogada = True
    while jogada: # Loop principal do jogo, continua enquanto a variavel jogada for True, ou seja, enquanto o jogo não terminar.

        for pilha in pilhas: # Loop para exibir as pilhas do jogo.
            print(f"Pilha {pilhas.index(pilha) + 1}: {pilha}") # index(pilha) + 1 é usado para exibir o numero da pilha, já que o index começa em 0.

        pilha_escolhida = input(f"\nVez do jogador {jogador}, escolha uma pilha\n").strip() # Solicita ao jogador que escolha uma pilha. 
            
        if pilha_escolhida.isdigit() == False: # Verifica se a entrada do jogador é um numero.
            print("Digite apenas numeros")
        elif int(pilha_escolhida) > len(pilhas) or int(pilha_escolhida) <= 0: # Verifica se a entrada do jogador é um numero valido de pilhas.
            print("Escolha um numero de 1 a 3")
        elif pilhas[int(pilha_escolhida) - 1] == []: # Verifica se a pilha escolhida pelo jogador está vazia.
            print("Essa pilha não tem mais palitos")
        else: # Se a entrada do jogador for valida, solicita ao jogador que escolha quantos palitos deseja retirar da pilha escolhida.
            while True: # Loop para solicitar ao jogador que escolha quantos palitos deseja retirar.
                    
                retirar_palito = input(f"\nEscolha um numero para retirar um ou mais palitos da pilha {int(pilha_escolhida)}\n").strip() 
                # Solicita ao jogador que escolha quantos palitos deseja retirar.

                if retirar_palito.isdigit() == False: # Verifica se a entrada do jogador é um numero.
                    print("Digite apenas numeros")
                elif len(pilhas[int(pilha_escolhida) - 1]) < int(retirar_palito) or int(retirar_palito) == 0: # Verifica se a entrada do jogador é um numero valido de palitos.
                    print("Reveja o numero de palitos contidos na pilha")
                else: # Se a entrada do jogador for valida, retira a quantidade de palitos escolhida pelo jogador da pilha escolhida.
                    for palito in range(int(retirar_palito)):
                        pilhas[int(pilha_escolhida) - 1].remove("|")
                    break

            terminou = []
            for pilha in pilhas: # Verifica se todas as pilhas estão vazias. 
                if pilha == []:
                    terminou.append(pilha)
            
            if len(terminou) == len(pilhas): # Se todas as pilhas estiverem vazias, o jogador que fez a última jogada é o vencedor.
                print(f"\nO jogador {jogador} venceu!")
                return
            else: # Se ainda houver palitos nas pilhas, o jogo continua e a vez passa para o jogador 2, ou se a vez for do jogador 2 retorna para o jogador 1.
                if jogador == 1:
                    jogador = 2
                else:
                    jogador = 1
               
main(pilhas) # Chama o procedimento principal do jogo, passando as pilhas como parametro.