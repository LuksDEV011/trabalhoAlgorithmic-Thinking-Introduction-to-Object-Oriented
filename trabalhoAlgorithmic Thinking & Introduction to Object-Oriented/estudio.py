from imovel import Imovel

# Classe filha que herda da classe pai Imovel
class Estudio(Imovel):
    # A classe Estudio tem seu próprio método init
    def __init__(self, tipo, valor_base, vagas=0):
        super().__init__(tipo, valor_base) # Serve para iniciar primeiramente o método construtor da classe pai para depois iniciar o da classe filha
        self.vagas = vagas
        
    def calcular_aluguel(self):
        self.valor_mensal = self.valor_base
        
        if self.vagas == 2:
            self.valor_mensal += 250
        elif self.vagas > 2:
            self.valor_mensal += 250 + (self.vagas - 2) * 60
            
        return self.valor_mensal 