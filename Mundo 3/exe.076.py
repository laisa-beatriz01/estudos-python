produtos = (
    'Lápis', 1.75, 'Borracha', 2.00, 'Caderno', 15.90,
    'Estojo', 25.00, 'Transferidor', 4.20, 'Compasso', 9.99,
)
print('-'*37)
print(f'{'Lista de Preços':^37}')
print('-'*37)
cont_1 = len(produtos)
cont_2 = 0
while cont_2 < cont_1:
    print(f'{produtos[cont_2]:.<30}R${produtos[cont_2 + 1]:>5.2f}')
    cont_2 += 2
print('-'*37)

