valor = input('Digite um valor de 0 até 9999: ')
valor_quantidade = len(valor)

if valor_quantidade == 4:
    print(f'Decompondo {valor} temos\n:')

    print(f'Unidade de milhar: {valor[0]}')
    print(f'Centena: {valor[1]}')
    print(f'Dezena: {valor[2]}')
    print(f'Unidade: {valor[3]}')

elif valor_quantidade == 3:
    print(f'Decompondo {valor} temos\n:')

    print(f'Centena: {valor[0]}')
    print(f'Dezena: {valor[1]}')
    print(f'Unidade: {valor[2]}')

elif valor_quantidade == 2:
    print(f'Decompondo {valor} temos\n:')

    print(f'Dezena: {valor[0]}')
    print(f'Unidade: {valor[1]}')

elif valor_quantidade == 1:
    print(f'Decompondo {valor} temos\n:')

    print(f'Unidade: {valor[0]}')

else:
    print('Valor invalido')

