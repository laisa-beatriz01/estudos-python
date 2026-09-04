cont = total_gasto = produtos_mais_1000 = preco_produto_barato = 0
nome_produto_barato = ' '
while True:
    print('-='*20)
    nome = input('Digite o nome do produto: ')
    preco = float(input('Preço: R$'))
    print('-'*40)
    total_gasto += preco
    cont += 1
    if cont == 1 or preco < preco_produto_barato:
        nome_produto_barato = nome
        preco_produto_barato = preco
    resposta = ' '
    if preco > 1000:
        produtos_mais_1000 += 1
    while resposta not in 'SN':
        resposta = input('Quer continuar? [S/N] ').upper()[0].strip()
    if resposta == 'N':
        break
print('-='*20)
print(f'Total gasto na compra: R${total_gasto:.2f}')
print(f'Produtos que custam mais de R$1000: {produtos_mais_1000}')
print(f'O produto MAIS BARATO foi o {nome_produto_barato}, custou R${preco_produto_barato:.2f}')

