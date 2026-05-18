class Retangulo: # Classe para representar um retangulo.

    def __init__(self, largura, altura): # Método construtor para guardar os atributos do retangulo, onde a largura e altura são passados como parametros.
        
        self.largura = largura
        self.altura = altura

    def calcular_area(self): # Procedimento para calcular a área do retangulo.
        
        if self.largura != 0 and self.altura != 0:
            area = self.largura * self.altura
            print(f"A area do Retangulo é: {area} Metro(s) Quadrado(s)")
        else:
            print("Valores igual a zero")

    def calcular_perimetro(self): # Procedimento para calcular o perímetro do retangulo.

        if self.largura != 0 and self.altura != 0:
            perimetro = self.largura * 2 + self.altura * 2
            print(f"O perimetro do retangulo é: {perimetro} Metro(s)")
        else:
            print("Valores igual a zero")

# def main(): # Procedimento principal onde executa o script.

    # Insira os metodos aqui.

# main()