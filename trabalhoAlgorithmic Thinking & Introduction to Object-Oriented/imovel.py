class Imovel: # Classe Pai
    # Método construtor, nele é definido todas as características que um imóvel precisa ter (iniciado sempre quando a classe é instânciada).
    def __init__(self, tipo, valor_base, quartos=1, garagem=False, criancas=True):
        self.tipo = tipo # Se é Apartamento, Casa ou Estudio
        self.valor_base = valor_base # Valor do Imóvel escolhido
        self.quartos = quartos # Quantidade de Quartos
        self.garagem = garagem # Se tem Garagem
        self.criancas = criancas # Se tem Crianças
        self.valor_mensal = 0.0 # Valor mensal
        
    # Função que calcula quanto será pago por mês
    def calcular_aluguel(self):
        self.valor_mensal = self.valor_base
        return self.valor_mensal # Retorna o valor
    