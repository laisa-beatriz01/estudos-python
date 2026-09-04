valor = int(input('digite um valor: '))
print(f'\nTabuada do {valor}:\n')

for i in range(1, 11):
    print(f'{i} x {valor} = {i * valor}')
print('-' *12)