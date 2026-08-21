class Quarto: # Classe para representar um quarto de hotel.
	
	def __init__(self, numero): # Método construtor para guardar os atributos do quarto, onde o numero do quarto é passado como parametro.
		
		self.numero = numero
		self.ocupado = False
		
class Hotel: # Classe para representar um hotel, onde os quartos serão cadastrados, reservados, liberados e listados.
	
	def __init__(self): # Método construtor para criar um hotel vazio, onde os quartos serão cadastrados posteriormente.
		
		self.quartos = []
		
	def cadastrar_quarto(self, quarto): # Procedimento para cadastrar um quarto no hotel, onde o quarto é passado como parametro.
		
		self.quartos.append(quarto)
		print("Quarto cadastrado")
		
	def reservar_quarto(self, numero): # Procedimento para reservar um quarto, onde o numero do quarto a ser reservado é passado como parametro.
		
		for quarto in self.quartos:
			if quarto.numero == numero:
				if quarto.ocupado == False:
					quarto.ocupado = True
					print(f"\nQuarto {quarto.numero} ocupado com sucesso")
					return
		else:
			print("\nQuarto ja esta ocupado")
				
	def liberar_quarto(self, numero): # Procedimento para liberar um quarto, onde o numero do quarto a ser liberado é passado como parametro.
		
		for quarto in self.quartos:
			if quarto.numero == numero:
				if quarto.ocupado == True:
					quarto.ocupado = False
					print(f"\nQuarto {quarto.numero} liberado com sucesso")
					return
		else:
			print("\nQuarto ja esta liberado")
		
	def listar_quartos_livres(self): # Procedimento para listar os quartos livres.
		
		print("="*28)
		print("="*6,"Quartos livres","="*6)
		print("="*28)
		
		for quarto in self.quartos:
			if quarto.ocupado == False:
				print(f"Quarto: {quarto.numero} - livre")
				
# def main(): # Procedimento principal onde executa o script.

	# Insira os metodos aqui.

# main()