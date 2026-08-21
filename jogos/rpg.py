from random import choice # Importa a função choice do módulo random

class Personagem: # Define a classe Personagem, que representa um personagem do jogo

    def __init__(self, nome, vida, mana, ataque): # Método construtor da classe, que inicializa os atributos do personagem

        self.nome = nome
        self.vida = vida
        self.mana_max = mana
        self.mana = self.mana_max
        self.ataque = ataque
        self.contador = 1

class Jogo: # Define a classe Jogo, que representa o jogo em si e contém as regras e mecânicas do jogo

    def __init__(self, *personagens): # Método construtor da classe, que recebe os personagens do jogo e define o jogador e o inimigo

        self.jogadores = [jogador for jogador in personagens]
        self.jogada = choice(self.jogadores)
        self.inimigo = self.jogadores[0] if self.jogada == self.jogadores[1] else self.jogadores[1]

    def atacar(self): # Método que representa a ação de atacar, onde o jogador causa dano ao inimigo e gasta mana
        
        dano = self.jogada.ataque
        self.jogada.mana -= 5
        self.jogada.contador += 1
        if self.inimigo.mana <= 0:
            self.inimigo.mana = 0
        
        self.receber_ataque(dano)
        
    def esperar(self): # Método que representa a ação de esperar, onde o jogador recupera mana e aumenta o contador
        
        self.jogada.mana += 10
        self.jogada.contador += 1
        if self.jogada.mana >= self.jogada.mana_max:
            self.jogada.mana = self.jogada.mana_max
        
    def ataque_especial(self): # Método que representa a ação de ataque especial, onde o jogador causa um dano maior ao inimigo e gasta mais mana, além de resetar o contador

        dano = (5 + self.jogada.ataque) * self.jogada.contador
        self.jogada.mana -= 15
        self.jogada.contador = 1
        if self.inimigo.mana <= 0:
            self.inimigo.mana = 0
        		 	
        self.receber_ataque(dano)
    
    def receber_ataque(self, dano): # Método que representa o recebimento de um ataque, onde o inimigo perde vida de acordo com o dano causado

        self.inimigo.vida -= dano
        print(f"\nO {self.inimigo.nome} recebeu {dano} de dano")
        if self.inimigo.vida <= 0:
            self.inimigo.vida = 0
    
    def turno(self): # Método que representa a troca de turno entre os jogadores, onde o jogador atual se torna o inimigo e vice-versa

        if self.jogada == self.jogadores[0]:
            self.jogada = self.jogadores[1]
            self.inimigo = self.jogadores[0]
        else:
            self.jogada = self.jogadores[0]
            self.inimigo = self.jogadores[1]

    def vitoria(self): # Método que verifica se o inimigo foi derrotado, ou seja, se sua vida chegou a zero

        if self.inimigo.vida == 0:
            return True

def main(): # Procedimento principal do jogo onde executa o script.
    
    personagem_1 = Personagem("Guerreiro", 150, 20, 20)
    personagem_2 = Personagem("Mago", 70, 70, 5)
    jogo = Jogo(personagem_1, personagem_2)

    init = True
    while init: # Loop principal do jogo, onde as ações dos jogadores são processadas e o estado do jogo é atualizado

        print(f"\nJogador: {jogo.jogada.nome}")
        print(f"Vida: {jogo.jogada.vida}")
        print(f"Mana: {jogo.jogada.mana}/{jogo.jogada.mana_max}")
        print(f"Ataque: {jogo.jogada.ataque}")
        print(f"Contador: {jogo.jogada.contador}")

        while True: # Loop para receber a ação do jogador

            acao = input(f"\nVez do {jogo.jogada.nome}, escolha uma ação (atacar/esperar/especial): ")
            
            if acao == "atacar": # Verifica se o jogador tem mana suficiente para atacar, caso contrário, exibe uma mensagem de erro
                if jogo.jogada.mana >= 5:
                    jogo.atacar()
                    break
                else:
                    print("\nSem mana")

            elif acao == "esperar":
                jogo.esperar()
                break

            elif acao == "especial": # Verifica se o jogador tem mana suficiente e o contador necessário para usar o ataque especial, caso contrário, exibe uma mensagem de erro
                if jogo.jogada.mana >= 15 and jogo.jogada.contador >= 3:
                    jogo.ataque_especial()
                    break
                else:
                    print("\nAtaque especial não disponivel")
            
            else: # Caso o jogador digite um comando inválido, exibe uma mensagem de erro
                print("\nComando invalido")
        
        if jogo.vitoria() == True: # Verifica se o jogador atual venceu, ou seja, se o inimigo foi derrotado, e exibe uma mensagem de vitória
            print(f"\nO {jogo.jogada.nome} venceu")
            return
        else: # Caso contrário, troca o turno para o próximo jogador
            jogo.turno()
        		
main()