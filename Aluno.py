class Aluno: # Crio uma classe Aluno para calcular a media do aluno

    def __init__(self, nome, *nota): # Método construtor para guardar o nome do aluno e a quantidade de notas usando *args
        
        self.nome = nome # String
        self.notas = nota # Tupla

    def calcular_media(self): # Função que calcula a média do aluno
        
        return sum(self.notas) / len(self.notas) # Float
    
    def situacao(self): # Procedimento que analisa se o aluno foi aprovado, reprovado ou esta de recuperação

        if self.calcular_media() >= 7:
            print("Aprovado")
        elif self.calcular_media() >= 5 and self.calcular_media() < 7:
            print("Recuperação")
        else:
            print("Reprovado")
        
    def mostrar_info(self): # Procedimento que mostra o nome e a média do aluno

        print(f"Aluno: {self.nome}")
        print(f"Media: {self.calcular_media():.2f}")

def main(): # Procedimento principal para executar o script

    # Insira os metodos aqui

# main()