from imovel import Imovel

# Classe filha que herda da classe pai Imovel
class Casa(Imovel):
    def calcular_aluguel(self):
        self.valor_mensal = self.valor_base
        
        if self.quartos == 2:
            self.valor_mensal += 250
        
        if self.garagem:
            self.valor_mensal += 300

        return self.valor_mensal