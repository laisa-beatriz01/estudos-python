valor = float(input('Preço das Compras: R$ '))
def menu():
    tipo = int(input('''Formas de Pagamento
[1] à VISTA DINHEIRO/CHEQUE
[2] à VISTA CARTÃO
[3] 2x no CARTÃO
[4] 3x ou mais no CARTÃO
Selecione uma opção: '''))
    return tipo

escolha = menu()

if escolha == 1:
    print(f'\nVocê ganhou 10% de desconto!\nPreço final: R${valor*0.90}')

elif escolha == 2:
    print(f'Você ganhou 5% de desconto\nPreço final: R${valor*0.95}')

elif escolha == 3:
    print(f'Parcela: 2x de R${valor/2}.\nPreço final: R${valor} ')

elif escolha == 4:
    parcela = int(input('Quantos parcelas deseja pagar: '))
    print(f'Você terá 20% de juros.\nParcela: {parcela:.2f}x de R${(valor*1.20)/parcela}; Preço final: R${valor*1.20}')

else:
    print('Valor Inválido!')




