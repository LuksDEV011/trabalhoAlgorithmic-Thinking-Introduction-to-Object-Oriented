from imovel import Imovel

# Classe filha, herda da classe pai Imovel
class Apartamento(Imovel):
    def calcular_aluguel(self): # Modificando o método da classe pai (isso se chama polimorfismo)
        self.valor_mensal = self.valor_base
        
        if self.quartos == 2:
            self.valor_mensal += 200
        
        if self.garagem:
            self.valor_mensal += 300
            
        if not self.criancas:
            self.valor_mensal *= 0.95 # Desconto de 5%
            
        return self.valor_mensal