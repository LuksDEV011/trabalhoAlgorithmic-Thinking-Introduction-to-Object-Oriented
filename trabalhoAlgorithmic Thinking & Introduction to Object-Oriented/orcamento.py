import csv

class Orcamento():
    def __init__(self, imovel, parcelas=5):
        self.imovel = imovel
        self.valor_contratado = 2000
        self.parcelas = parcelas
        
    # Faz o calculo do orcamento tanto mensal como anual
    def gerar_orcamento(self):
        aluguel = self.imovel.calcular_aluguel() # Calcula o aluguel do imóvel escolhido
        contrato_parcela = self.valor_contratado / self.parcelas # Divide os 2000 por 5
        total_mensal = aluguel + contrato_parcela
        total_ano = (aluguel * 12) + self.valor_contratado
        return aluguel, contrato_parcela, total_mensal, total_ano
    
    # Gera o documento csv com as informações de cada mês
    def gerar_csv(self):
        nome_arquivo = f'orcamento_{self.imovel.tipo.lower()}.csv'
        aluguel, contrato_parcela, total_mensal, total_ano = self.gerar_orcamento()
        
        # Cria ou edita o documento com o mesmo nome do arquivo (utiliza codificação utf-8 que permite acentos)
        with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:
            writer = csv.writer(arquivo) # Escreverá no documento
            writer.writerow(["Mês", "Parcela do Contratado", 'Valor Mensal Total']) # Primeira linha do documento
            for mes in range(1, 13): # Contador que pega todos os 12 meses de um ano (coloca até 13 por ele ignorar o último número)
                if mes > 5: # A partir do 6º mês, o contratante não paga a parcela do contrato
                    writer.writerow([mes, f'R$0.00', f'R${aluguel:,.2f}']) 
                else:               
                    writer.writerow([mes, f'R${contrato_parcela:,.2f}', f'R${total_mensal:,.2f}'])
        return nome_arquivo