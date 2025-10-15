from apartamento import Apartamento
from casa import Casa
from estudio import Estudio
from orcamento import Orcamento

# Função que irá pegar toda a parte de orçamento
def getOrcamento(alocacao):
    orc = Orcamento(alocacao)

    aluguel, contrato_parcela, total_mensal, total_ano = orc.gerar_orcamento()
    print(f'Aluguel Mensal: R${aluguel:,.2f}')
    print(f'Valor Parcelas do Contrato: R${contrato_parcela:,.2f}')
    print(f'Total nos 5 primeiros Meses: R${total_mensal:,.2f}')
    print(f'Total no Ano: R${total_ano:,.2f}')

    nome_arquivo = orc.gerar_csv()
    print(f"Arquivo CSV gerado com sucesso: {nome_arquivo}")

imovel = ''
quartos = 1
valor_base = 0
garagem = True
criancas = True

# Tratamento de exceções caso o usuário digite uma letra
try:
    print("Seja muito bem-vindo a empresa R.M Alocações")
    print('''Posuímos as seguintes alocações:
    [1] Apartamento de 1 quarto: R$700,00
    [2] Casas de 1 cômodo: R$900,00
    [3] Estudio: R$1200,00 ''')
    escolha = int(input("O que deseja alugar? "))
    
    # Verificando a escolha do usuário
    if escolha == 1:
        valor_base = 700
        
        qtd_comodos = input('Gostaria de um apartamento com dois quartos? (Acrescentado R$200,00 na mensalidade) [S/N] ').strip()[0] # Remove os espaços do inicio e pega somente a primeira letra
        if qtd_comodos in 'Ss': # Verifica se a letra está entre S ou s
            quartos = 2
            
        tem_garagem = input('Gostaria de incluir uma vaga de garagem? (Acrescentado R$300,00 na mensalidade) [S/N] ').strip()[0]
        if tem_garagem not in 'Ss': # Verifica se a letra não está entre S ou s
            garagem = False
        
        tem_criancas = input('Possuí crianças? (desconto de 5% caso não possua) [S/N] ')
        if tem_criancas not in 'Ss':
            criancas = False
            
        # Cria uma instância da classe Apartamento passando os parâmetros pedidos no construtor da classe
        apto = Apartamento('Apartamento', valor_base, quartos, garagem, criancas)
        getOrcamento(apto) # Chama o método do orcamento
            
    elif escolha == 2:
        valor_base = 900
        
        qtd_comodos = input('Gostaria de uma casa com dois quartos? (Acrescentado R$200,00 na mensalidade) [S/N] ').strip()[0]
        if qtd_comodos in 'Ss':
            quartos = 2
            
        tem_garagem = input('Gostaria de incluir uma vaga de garagem? (Acrescentado R$300,00 na mensalidade) [S/N] ').strip()[0]
        if tem_garagem not in 'Ss':
            garagem = False
        
        casa = Casa('Casa', valor_base, quartos, garagem, criancas)
        getOrcamento(casa)

    elif escolha == 3:
        valor_base = 1200
        
        try:
            print('''Temos a quantidade de vagas do estacionamento no estudio onde:
-> Será cobrado R$250.00 por 2 vagas
-> Adicionado R$60.00 caso queira mais de 2''')
            qtd_vagas = int(input('Quantas vagas gostaria de ter? '))
            estudio = Estudio('Estudio', valor_base, qtd_vagas)
            getOrcamento(estudio)
        except ValueError:
            print('Erro!!!')
    else:
        print('Opção Inválida!!!')
except ValueError:
    print("Opção Inválida!!!")