class Personagem: # Classe para representar um personagem em um jogo de RPG.

    def __init__(self, nome, vida, ataque): # Método construtor para guardar os atributos do personagem, onde o nome, vida e ataque são passados como parametros.
        
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def atacar_personagem(self, inimigo): # Procedimento para atacar um personagem, onde o personagem inimigo é passado como parametro.

        print(f"{self.nome} atacou {inimigo.nome}")

        inimigo.receber_dano(self.ataque) # O personagem inimigo recebe o dano do ataque do personagem atacante, onde o valor do ataque é passado como parametro.

    def receber_dano(self, dano): # Procedimento para receber dano, onde o valor do dano é passado como parametro.

        self.vida -= dano
        
        if self.vida < 0:
            self.vida = 0
            print(f"{self.nome} morreu")
        
        print(f"O {self.nome} recebeu {dano} de dano")

    def mostrar_info(self): # Procedimento para mostrar as informações do personagem.

        print(f"Classe: {self.nome}")
        print(f"Vida: {self.vida}")

# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()